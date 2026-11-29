# PARTIAL: Framework ceiling used up before the end of the term (TED text), strict object join

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.50 (95% interval 0.85 to 2.64) over a baseline of 26%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 96 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 20 of 50 (95% interval 28% to 54%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 40%; n=50) |
| Baseline 2: matched organisations without the signal | 1.2% (243 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.50 (95% interval 0.85 to 2.64) |
| Lift over matched organisations | 18.64 (95% interval 2.85 to 121.96) |
| Lead time (signal to tender) | median 124.5 days; middle half 40.8 to 247.5; 75% at least 30 days ahead (n=20) |
| Real tenders in scope | 8464; caught 56 (0.7%); missed 8408 |
| Of those in Viran's dataset | 113 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 73 | 27% (20) | 0.4% (33 of 8464) | 1.97 |
| balanced | 365 | 50 | 40% (20) | 0.7% (56 of 8464) | 1.50 |
| wide | 540 | 35 | 43% (15) | 0.8% (66 of 8464) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 28% to 54% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.50 (95% interval 0.85 to 2.64) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 18.64 (95% interval 2.85 to 121.96) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 124.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-04: before 40% (14 of 35), after 40% (6 of 15)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 96.

## Out of time
- cut 2025-06-04: before 40% (14 of 35), after 40% (6 of 15). Holds.

## Organisations
- 59 organisations in the signals, 59 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 35 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-16: Община Варна, modification notice, phrase bg:XW: „Доставка на мляко и млечни продукти за приготвяне на храна за децата от неорганизирания контингент – деца в детските ку | ...по обществена поръчка с уникален номер 0081-2022-0045. да се чете: член 4. (4.1) договорът влиза в сила след изчерпване на финансовия ресур. [source](https://ted.europa.eu/en/notice/-/detail/27218-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2024-01-16.  
  **Happened** 2023-09-13, 240 days later: ОБЩИНА ВАРНА, „Доставка чрез покупка на хранителни продукти за приготвяне на храна за децата от неорганизирания контингент ....по обособени позиции”. [ted:552280-2023](https://ted.europa.eu/en/notice/-/detail/552280-2023)
- **Saw** 2023-04-25: Landeshauptstadt Stuttgart, Haupt- und Personalamt, Abt. Allgemeiner Service, Zentraler Einkauf, result notice, phrase de:XW: Rahmenvereinbarung über die Lieferung von Etagenbetten | ...justification: da der bestehende rahmenvertrag vorzeitig ausgeschöpft wurde, muss ein neuer rahmenvertrag geschlossen werden. eine ausschreibung di.... [source](https://ted.europa.eu/en/notice/-/detail/244892-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2024-04-24.  
  **Happened** 2023-08-25, 122 days later: Landeshauptstadt Stuttgart, Haupt- und Personalamt, Abt. Allgemeiner Service, Zentraler Einkauf, Medienmöbel und Medienwagen. [ted:514471-2023](https://ted.europa.eu/en/notice/-/detail/514471-2023)
- **Saw** 2024-04-18: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, modification notice, phrase es:XS: Contratación de los servicios de apoyo al traslado de los trabajadores pertenecientes a la plantilla de empresas asociad | ... que ha repercutido con un aumento del flujo de pacientes en todas sus unidades especializadas, provocando el agotamiento anticipado del pr. [source](https://ted.europa.eu/en/notice/-/detail/231811-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2025-04-18.  
  **Happened** 2024-05-13, 25 days later: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, Contratación de los servicios de apoyo al traslado de los trabajadores pertenecientes a la plantilla de empresas asociadas a FRATERNIDAD-MUPRESPA y sus acompañantes.. [ted:278555-2024](https://ted.europa.eu/en/notice/-/detail/278555-2024)
- **Saw** 2025-06-03: JAVNO PODJETJE ENERGETIKA LJUBLJANA d.o.o., result notice, phrase sl:XW: ENLJ-VOD-SP-129/25 – »Pravna podpora na projektu PPE-TOL« | ... daljše angažiranosti obstoječega izvajalca. zaradi povečanega obsega dela se je prej kot je bilo pričakovano izčrpala vrednost okvirnega sporazuma z dne 23.3.2021. zaradi vključenosti te odvetniške d.... [source](https://ted.europa.eu/en/notice/-/detail/358158-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-06-03.  
  **Happened** 2025-06-13, 10 days later: JAVNO PODJETJE ENERGETIKA LJUBLJANA d.o.o., ENLJ-VOD-SP-120/25-Pravna podpora na projektu BIOMASA. [ted:381265-2025](https://ted.europa.eu/en/notice/-/detail/381265-2025)
- **Saw** 2025-07-09: sihtasutus Põhja-Eesti Regionaalhaigla, modification notice, phrase et:XW: Microsoft litsentid ja tugiteenus | ... planeeritavusega. microsoft 365 e3 litsentside kolmeaastane maksumus ületab algselt hinnatud summa, mistõttu täitub lepingu rahaline maht üle aasta varem planeeritud perioodist. suurendamine tuleneb .... [source](https://ted.europa.eu/en/notice/-/detail/447594-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV class (first 5 digits) that has both of the two most distinctive words of the old title, within 365 days. Window closes 2026-07-09.  
  **Happened** 2026-04-24, 289 days later: sihtasutus Põhja-Eesti Regionaalhaigla, Microsoft litsentsid. [ted:283649-2026](https://ted.europa.eu/en/notice/-/detail/283649-2026)

Signals with no tender (false alarms): 2023-03-17 atih; 2024-06-07 Nemzeti Koncessziós Iroda; 2025-06-04 Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság.
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
