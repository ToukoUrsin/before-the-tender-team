# PROVEN: Lithuania: 2023-2024 plan lines marked as international procedure, energy (CPV 09, 31, 65)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line marked as an international procedure for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1281 in the file, 1111 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 151 of 1111 (95% interval 12% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.8% (organisation level; after the signal: 14%; n=1111) |
| Baseline 2: matched organisations without the signal | 0.3% (25 control organisations) |
| Same organisations, same length of time just before the signal | 5.3% |
| Lift over random days | 2.83 (95% interval 2.10 to 3.83) |
| Lift over matched organisations | 40.95 (95% interval 14.65 to 114.46) |
| Lead time (signal to tender) | median 39.0 days; middle half 9.0 to 88.5; 58% at least 30 days ahead (n=151) |
| Real tenders in scope | 947; caught 190 (20%); missed 757 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1111 | 12% (133) | 17% (159 of 947) | 4.20 |
| balanced | 365 | 1111 | 14% (151) | 20% (190 of 947) | 2.83 |
| wide | 540 | 1111 | 15% (165) | 24% (230 of 947) | 2.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1111 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.83 (95% interval 2.10 to 3.83) over a baseline of 4.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.95 (95% interval 14.65 to 114.46) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-29: before 14% (108 of 782), after 13% (43 of 329)

## Leakage
- Signals with any linked tender: 169. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 29 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-29: before 14% (108 of 782), after 13% (43 of 329). Holds.

## Organisations
- 383 organisations in the signals, 292 found as buyers in the corpus (34 exact name, 4 by name inside name, 10 by key words, 244 by national id); 91 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-04: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Nepertraukiamo maitinimo šaltinių remonto paslaugų (įskaitant atsargines dalis) pirkimas (6354) | CPV 31154000 50532000 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value 51239,67 (247312). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/247312?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-04-03.  
  **Happened** 2023-04-12, 8 days later: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Nepertraukiamo maitinimo šaltinių remonto paslaugų (įskaitant atsargines dalis) pirkimas (6354). [ted:220007-2023](https://ted.europa.eu/en/notice/-/detail/220007-2023)
- **Saw** 2023-05-18: Viešoji įstaiga Kauno regiono atliekų tvarkymo centras, Kauno MBA dyzelinio kuro su pristatymu pirkimas | CPV 09134200 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value 256800,00 (264113). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/264113?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-05-17.  
  **Happened** 2023-05-23, 5 days later: Viešoji įstaiga Kauno regiono atliekų tvarkymo centras, Dyzelinio kuro komposto vartytuvams su pristatymu į Kauno MBA pirkimas. [ted:306890-2023](https://ted.europa.eu/en/notice/-/detail/306890-2023)
- **Saw** 2024-02-12: Valstybės sienos apsaugos tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, Dyzelinio krosnių kuro pirkimas | CPV 09135100 | planned start: 2024-III ketv. - 2024-IV ketv. | Atviras konkursas | value 123966.94 (311470). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/311470?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-02-11.  
  **Happened** 2024-08-13, 183 days later: Valstybės sienos apsaugos tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, Dyzelinio krosnių kuro (žymėto) pirkimas. [ted:487762-2024](https://ted.europa.eu/en/notice/-/detail/487762-2024)
- **Saw** 2024-03-04: Energy cells, UAB, Elektros energijos pirkimas | CPV 09310000 | planned start: 2024-I ketv. - 2024-I ketv. | Atviras konkursas | value 1 (318381). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/318381?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-04.  
  **Happened** 2024-04-12, 39 days later: Energy cells, UAB, Elektros energijos, būtinos Energy cells, UAB baterijų energijos kaupimo sistemos veikimui ir izoliuoto darbo rezervo paslaugos teikimui, pirkimas. [ted:216256-2024](https://ted.europa.eu/en/notice/-/detail/216256-2024)
- **Saw** 2024-05-13: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Šviestuvai, jų priedai (8234) | CPV 31521000 31532000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value 180000 (294543). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/294543?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for energy (CPV 09, 31, 65), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-05-13.  
  **Happened** 2024-08-08, 87 days later: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, ŠVIESTUVAI, JŲ PRIEDAI Nr. 8234. [ted:479020-2024](https://ted.europa.eu/en/notice/-/detail/479020-2024)

Signals with no tender (false alarms): 2022-12-29 Uždaroji akcinė bendrovė "Plungės šilumos tinklai" (234510); 2023-03-15 Valstybinė augalininkystės tarnyba prie Žemės ūkio ministerijos (271142); 2024-02-22 Viešoji įstaiga Marijampolės ligoninė (314871).
Tenders with no signal (misses): [ted:825164-2026](https://ted.europa.eu/en/notice/-/detail/825164-2026) 2026-11-27; [ted:825437-2026](https://ted.europa.eu/en/notice/-/detail/825437-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
