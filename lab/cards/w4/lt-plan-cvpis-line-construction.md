# PARTIAL: Lithuania: 2023-2024 plan lines, construction works (CPV 45)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PARTIAL.** fails: hit rate (6.2%, 95% interval 5.5% to 6.8% (lower end must reach 10%))

| | |
|---|---|
| Signals | 5986 in the file, 5559 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.2%: 342 of 5559 (95% interval 5.5% to 6.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.0% (organisation level; after the signal: 6.2%; n=5559) |
| Baseline 2: matched organisations without the signal | 0.3% (24 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 3.13 (95% interval 2.53 to 3.87) |
| Lift over matched organisations | 20.51 (95% interval 12.57 to 33.47) |
| Lead time (signal to tender) | median 64.5 days; middle half 16.0 to 158.0; 65% at least 30 days ahead (n=342) |
| Real tenders in scope | 2185; caught 549 (25%); missed 1636 |
| Of those in Viran's dataset | 18 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5559 | 4.9% (272) | 18% (388 of 2185) | 3.90 |
| balanced | 365 | 5559 | 6.2% (342) | 25% (549 of 2185) | 3.13 |
| wide | 540 | 5559 | 7.2% (403) | 31% (677 of 2185) | 3.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5559 scoreable signals (need 30)
- FAIL **hit rate**: 6.2%, 95% interval 5.5% to 6.8% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.13 (95% interval 2.53 to 3.87) over a baseline of 2.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.51 (95% interval 12.57 to 33.47) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-14: before 5.5% (215 of 3937), after 7.8% (127 of 1622)

## Leakage
- Signals with any linked tender: 473. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 51 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-14: before 5.5% (215 of 3937), after 7.8% (127 of 1622). Holds.

## Organisations
- 512 organisations in the signals, 336 found as buyers in the corpus (35 exact name, 1 by name inside name, 20 by key words, 280 by national id); 176 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-22: Alytaus miesto savivaldybės administracija, Alytaus miesto gatvių apšvietimo modernizavimo darbai III etapas | CPV 45316110 | planned start: 2023-I ketv. - 2023-II ketv. | Atviras konkursas | value - (252456). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/252456?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-02-22.  
  **Happened** 2023-03-10, 16 days later: Alytaus miesto savivaldybės administracija, Alytaus miesto gatvių apšvietimo modernizavimo II etapo darbai. [ted:146758-2023](https://ted.europa.eu/en/notice/-/detail/146758-2023)
- **Saw** 2023-04-07: Kauno miesto savivaldybės administracija, Kauno miesto susisiekimo komunikacijų rem. ir rekonstrukcijos darbų(Aleksoto, Panemunės, Šilainių, Vilijampolės sen)pirkimas | CPV 45233252 71320000 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value 75381818,18 (275270). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/275270?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-04-06.  
  **Happened** 2023-04-12, 5 days later: Kauno miesto savivaldybės administracija, Kauno miesto susisiekimo komunikacijų remonto ir rekonstrukcijos darbų pirkimas. [ted:220385-2023](https://ted.europa.eu/en/notice/-/detail/220385-2023)
- **Saw** 2023-06-02: Infrastruktūros valdymo agentūra, 1.3.1.7.1 Garažų paskirties pastato 98G1p, Karaliaus Mindaugo g. 11, Ruklos sen., Jonavos r., rekonstravimo statybos darbai | CPV 45216200 | planned start: 2023-III ketv. - 2023-III ketv. | Atviras konkursas (supaprastintas) | value  (280212). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/280212?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-06-01.  
  **Happened** 2024-02-08, 251 days later: Infrastruktūros valdymo agentūra, SPORTO PASKIRTIES PASTATO, SPORTO PASKIRTIES INŽINERINIŲ STATINIŲ, KELIŲ, KITOS PASKIRTIES INŽINERINIŲ STATINIŲ KARALIAUS MINDAUGO G. 11, RUKLOS K. STATYBOS DARBŲ SU PROJEKTAVIMO PASLAUGOMIS PIRK. [ted:82663-2024](https://ted.europa.eu/en/notice/-/detail/82663-2024)
- **Saw** 2024-01-18: Valstybės įmonė Ignalinos atominė elektrinė, 117/1 pastato griovimo darbai | CPV 45110000 | planned start: 2024-III ketv. - 2024-III ketv. | Atviras konkursas (supaprastintas) | value  (303366). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/303366?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-17.  
  **Happened** 2024-06-24, 158 days later: Valstybės įmonė Ignalinos atominė elektrinė, Griovimo darbų pirkimas, siekiant sukurti dinaminę pirkimo sistemą. [ted:373751-2024](https://ted.europa.eu/en/notice/-/detail/373751-2024)
- **Saw** 2024-09-18: Šiaulių miesto savivaldybės administracija, Serbentų gatvės remonto darbai | CPV 45233142 | planned start: 2024-IV ketv. - 2024-IV ketv. | Atviras konkursas | value vnt (342086). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/342086?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for construction works (CPV 45), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-09-18.  
  **Happened** 2024-11-21, 64 days later: Šiaulių apskaitos centras, Serbentų gatvės remonto darbai. [ted:711872-2024](https://ted.europa.eu/en/notice/-/detail/711872-2024)

Signals with no tender (false alarms): 2023-01-02 Šilalės rajono savivaldybės administracija (235650); 2023-06-02 Lietuvos sveikatos mokslų universitetas (246205); 2024-03-05 Tauragės rajono savivaldybės administracija (318624).
Tenders with no signal (misses): [ted:826258-2026](https://ted.europa.eu/en/notice/-/detail/826258-2026) 2026-11-27; [ted:820588-2026](https://ted.europa.eu/en/notice/-/detail/820588-2026) 2026-11-26; [ted:822400-2026](https://ted.europa.eu/en/notice/-/detail/822400-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
