# PROVEN: Lithuania: 2023-2024 plan lines marked as international procedure, IT (CPV 48, 72, 30)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line marked as an international procedure for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3045 in the file, 2772 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 870 of 2772 (95% interval 30% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 31%; n=2772) |
| Baseline 2: matched organisations without the signal | 0.5% (50 control organisations) |
| Same organisations, same length of time just before the signal | 8.5% |
| Lift over random days | 4.65 (95% interval 4.00 to 5.39) |
| Lift over matched organisations | 60.03 (95% interval 35.82 to 100.61) |
| Lead time (signal to tender) | median 42.0 days; middle half 9.0 to 120.8; 59% at least 30 days ahead (n=870) |
| Real tenders in scope | 3811; caught 1120 (29%); missed 2691 |
| Of those in Viran's dataset | 119 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2772 | 26% (731) | 24% (899 of 3811) | 6.32 |
| balanced | 365 | 2772 | 31% (870) | 29% (1120 of 3811) | 4.65 |
| wide | 540 | 2772 | 33% (906) | 32% (1214 of 3811) | 3.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2772 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 30% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.65 (95% interval 4.00 to 5.39) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 60.03 (95% interval 35.82 to 100.61) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-13: before 30% (582 of 1944), after 35% (288 of 828)

## Leakage
- Signals with any linked tender: 942. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 160 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-13: before 30% (582 of 1944), after 35% (288 of 828). Holds.

## Organisations
- 275 organisations in the signals, 253 found as buyers in the corpus (28 exact name, 1 by name inside name, 5 by key words, 219 by national id); 22 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-13: Valstybės įmonė Valstybinių miškų urėdija, Kibernetinių grėsmių stebėjimo bei suvaldymo paslaugos pirkimas | CPV 72200000 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value  (240945). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/240945?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-13.  
  **Happened** 2023-09-01, 231 days later: Valstybės įmonė Valstybinių miškų urėdija, KIBERNETINIŲ GRĖSMIŲ STEBĖJIMO BEI SUVALDYMO PASLAUGOS. [ted:527685-2023](https://ted.europa.eu/en/notice/-/detail/527685-2023)
- **Saw** 2023-10-02: Greitosios medicinos pagalbos tarnyba, DU apskaitos programos Bonus standartinės versijos su papildomu personalo apskaitos programos LABBIS VSAFAS standartinės versijos priežiūros, palaikymo, modifikavimo ir susijusios paslaugos | CPV 72200000 | planned start: 2023-III ketv. - 2023-IV ketv. | Atviras konkursas | value 200000,00 (288079). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/288079?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-10-01.  
  **Happened** 2023-10-06, 4 days later: Greitosios medicinos pagalbos tarnyba, DARBO UŽMOKESČIO APSKAITOS PROGRAMOS BONUS STANDARTINĖS VERSIJOS SU PAPILDOMU PERSONALO APSKAITOS MODULIU IR BUHALTERINĖS APSKAITOS PROGRAMOS LABBIS VSAFAS STANDARTINĖS VERSIJOS PRIEŽIŪRA. [ted:605270-2023](https://ted.europa.eu/en/notice/-/detail/605270-2023)
- **Saw** 2024-02-06: Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, Gyventojų pajamų mokesčio informacinės sistemos (GYPAS) priežiūros paslaugų viešasis pirkimas | CPV 72250000 72253200 | planned start: 2024-I ketv. - 2024-II ketv. | Atviras konkursas | value 247934 (309996). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/309996?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-02-05.  
  **Happened** 2024-02-15, 9 days later: Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, Gyventojų pajamų mokesčio informacinės sistemos (GYPAS) priežiūros paslaugų viešasis pirkimas. [ted:96860-2024](https://ted.europa.eu/en/notice/-/detail/96860-2024)
- **Saw** 2024-03-29: Valstybinė akreditavimo sveikatos priežiūros veiklai tarnyba prie Sveikatos apsaugos ministerijos, VASPT tvarkomų registro ir informacinių sistemų (LICREG, SPĮLIS, TechnoMedtas) priežiūros ir vystymo paslaugos | CPV 72220000 | planned start: 2024-I ketv. - 2024-IV ketv. | Atviras konkursas | value 289256 (332160). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/332160?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-29.  
  **Happened** 2024-05-10, 42 days later: Valstybinė akreditavimo sveikatos priežiūros veiklai tarnyba prie Sveikatos apsaugos ministerijos, VASPT tvarkomų registro ir informacinių sistemų (LICREG, SPĮLIS, TechnoMedtas) priežiūros ir vystymo paslaugos. [ted:277430-2024](https://ted.europa.eu/en/notice/-/detail/277430-2024)
- **Saw** 2024-10-09: Lietuvos sveikatos mokslų universitetas, Audiovizualinė įranga (Kardiologijos kl.) | CPV 30200000 32321200 | planned start: 2024-IV ketv. - 2024-IV ketv. | Atviras konkursas | value 182148,76 (343002). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/343002?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-10-09.  
  **Happened** 2025-02-06, 120 days later: Lietuvos sveikatos mokslų universitetas, Audiovizualinės įrangos Kardiologijos klinikai pirkimas (Atviras konkursas). [ted:83066-2025](https://ted.europa.eu/en/notice/-/detail/83066-2025)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235670); 2023-05-15 Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos (277823); 2024-02-29 Lietuvos Respublikos ryšių reguliavimo tarnyba (316887).
Tenders with no signal (misses): [ted:825771-2026](https://ted.europa.eu/en/notice/-/detail/825771-2026) 2026-11-27; [ted:826360-2026](https://ted.europa.eu/en/notice/-/detail/826360-2026) 2026-11-27; [ted:826553-2026](https://ted.europa.eu/en/notice/-/detail/826553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
