# PROVEN: Lithuania: 2023-2024 plan lines marked as international procedure, design and engineering services (CPV 71)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line marked as an international procedure for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2807 in the file, 2745 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 481 of 2745 (95% interval 16% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 18%; n=2745) |
| Baseline 2: matched organisations without the signal | 0.7% (35 control organisations) |
| Same organisations, same length of time just before the signal | 5.0% |
| Lift over random days | 4.66 (95% interval 3.79 to 5.72) |
| Lift over matched organisations | 23.49 (95% interval 15.14 to 36.43) |
| Lead time (signal to tender) | median 49.0 days; middle half 12.0 to 143.0; 60% at least 30 days ahead (n=481) |
| Real tenders in scope | 2690; caught 647 (24%); missed 2043 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2745 | 15% (407) | 19% (511 of 2690) | 5.97 |
| balanced | 365 | 2745 | 18% (481) | 24% (647 of 2690) | 4.66 |
| wide | 540 | 2745 | 19% (513) | 28% (750 of 2690) | 4.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2745 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 16% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.66 (95% interval 3.79 to 5.72) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.49 (95% interval 15.14 to 36.43) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 49.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-07: before 14% (276 of 1928), after 25% (205 of 817)

## Leakage
- Signals with any linked tender: 560. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 85 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-07: before 14% (276 of 1928), after 25% (205 of 817). Holds.

## Organisations
- 184 organisations in the signals, 171 found as buyers in the corpus (16 exact name, 0 by name inside name, 3 by key words, 152 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-26: Akmenės rajono savivaldybės administracija, Nekilnojamojo turto kadastrinių matavimų ir kadastrinių bylų parengimo ir/ar jų tikslinimo paslaugos pirkimas | CPV 71354300 | planned start: 2023-I ketv. - 2023-IV ketv. | Atviras konkursas | value 19834.71 (245605). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/245605?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-26.  
  **Happened** 2023-01-31, 5 days later: Akmenės rajono savivaldybės administracija, Nekilnojamojo turto kadastrinių matavimų ir kadastrinių bylų parengimo ir/ar jų tikslinimo paslaugų pirkimas. [ted:62603-2023](https://ted.europa.eu/en/notice/-/detail/62603-2023)
- **Saw** 2023-03-15: Marijampolės savivaldybės administracija, Marijampolės sav. terit. esančių ir nuosavybės teise priklausančių statinių - kelių (gatvių), įv. paskirties aikštelių kadastrinių matavimų ir bylų parengimo ar tikslinimo paslaugos | CPV 71354300 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value 50000 (269861). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/269861?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-14.  
  **Happened** 2023-03-27, 12 days later: Marijampolės savivaldybės administracija, Marijampolės sav. teritorijoje esančių ir nuosavybės teise priklausančių statinių - kelių (gatvių), įvairios paskirties aikštelių kadastrinių matavimų ir bylų parengimo ar tikslinimo paslaugos. [ted:180604-2023](https://ted.europa.eu/en/notice/-/detail/180604-2023)
- **Saw** 2023-03-17: Kėdainių rajono savivaldybės administracija, Kėdainių miesto HTS ant Dotnuvėlės upės techninio darbo projekto parengimo paslaugos | CPV 71240000 | planned start: 2023-II ketv. - 2023-III ketv. | Atviras konkursas | value - (250408). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/250408?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-16.  
  **Happened** 2023-08-07, 143 days later: Kėdainių rajono savivaldybės administracija, Kėdainių miesto HTS ant Dotnuvėlės upės techninio darbo projekto parengimo paslaugos. [ted:479734-2023](https://ted.europa.eu/en/notice/-/detail/479734-2023)
- **Saw** 2024-01-19: AB "LTG Infra", 25187 „Rail Baltica“ geležinkelio infrastruktūros Panevėžio mazge projektavimo ir statinio projekto vykdymo priežiūros paslaugos | CPV 71320000 | planned start: 2024-IV ketv. - 2024-IV ketv. | Skelbiamos derybos | value  (304286). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/304286?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-18.  
  **Happened** 2024-10-03, 258 days later: AB "Lietuvos geležinkeliai", 27683 KVS: REGIONINIŲ STOČIŲ IR GELEŽINKELIO MAZGŲ PROJEKTAVIMO PASLAUGOS. [ted:594695-2024](https://ted.europa.eu/en/notice/-/detail/594695-2024)
- **Saw** 2024-05-15: Klaipėdos miesto savivaldybės administracija, Atgimimo a. Danės g. 17B Klaipėdoje, įrengiant požeminę automobilių saugyklą rekonstravimo darbų projekto techninės priežiūros paslaugų pirkimas ir projekto valdymas | CPV 71247000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value  (335968). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/335968?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line marked as an international procedure for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-05-15.  
  **Happened** 2024-07-03, 49 days later: Klaipėdos miesto savivaldybės administracija, Atgimimo a. Danės g. 17B Klaipėdoje, įrengiant požeminę automobilių saugyklą rekonstravimo darbų projekto techninės priežiūros paslaugų pirkimas ir projekto valdymas. [ted:397133-2024](https://ted.europa.eu/en/notice/-/detail/397133-2024)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235311); 2023-03-17 Akcinė bendrovė "Via Lietuva" (272220); 2024-03-04 Akmenės rajono savivaldybės administracija (317946).
Tenders with no signal (misses): [ted:825464-2026](https://ted.europa.eu/en/notice/-/detail/825464-2026) 2026-11-27; [ted:825670-2026](https://ted.europa.eu/en/notice/-/detail/825670-2026) 2026-11-27; [ted:826258-2026](https://ted.europa.eu/en/notice/-/detail/826258-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
