# PROVEN: Lithuania: 2023-2024 plan lines, design and engineering (CPV 71)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5312 in the file, 5190 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 595 of 5190 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 11%; n=5190) |
| Baseline 2: matched organisations without the signal | 0.5% (27 control organisations) |
| Same organisations, same length of time just before the signal | 3.4% |
| Lift over random days | 3.87 (95% interval 3.26 to 4.60) |
| Lift over matched organisations | 20.61 (95% interval 14.21 to 29.87) |
| Lead time (signal to tender) | median 60.0 days; middle half 14.0 to 169.5; 63% at least 30 days ahead (n=595) |
| Real tenders in scope | 2764; caught 706 (26%); missed 2058 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5190 | 8.9% (463) | 20% (549 of 2764) | 4.79 |
| balanced | 365 | 5190 | 11% (595) | 26% (706 of 2764) | 3.87 |
| wide | 540 | 5190 | 12% (648) | 30% (833 of 2764) | 3.69 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5190 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 11% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.87 (95% interval 3.26 to 4.60) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.61 (95% interval 14.21 to 29.87) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-13: before 9.3% (342 of 3686), after 17% (253 of 1504)

## Leakage
- Signals with any linked tender: 730. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 97 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-13: before 9.3% (342 of 3686), after 17% (253 of 1504). Holds.

## Organisations
- 260 organisations in the signals, 227 found as buyers in the corpus (22 exact name, 0 by name inside name, 4 by key words, 201 by national id); 33 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-02: Valstybės įmonė Ignalinos atominė elektrinė, IAE trumpaamžių mažai ir vidutiniškai radioaktyvių atliekų paviršinio atliekyno techninio projekto koregavimo ir projekto vykdymo priežiūros paslaugų pirkimas | CPV 71320000 | planned start: 2023-I ketv. - 2023-I ketv. | Atviras konkursas | value  (235759). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/235759?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-02.  
  **Happened** 2023-03-03, 60 days later: Valstybės įmonė Ignalinos atominė elektrinė, IAE mažai ir vidutiniškai radioaktyvių trumpaamžių atliekų paviršinio atliekyno techninio projekto koregavimo ir I/A, II/A statybos etapų projekto vykdymo priežiūros paslaugų pirkimas. [ted:129233-2023](https://ted.europa.eu/en/notice/-/detail/129233-2023)
- **Saw** 2023-01-27: Akcinė bendrovė Lietuvos oro uostai, Projektavimo ir su projekto parengimu susijusios paslaugos | CPV 71320000 | planned start: 2023-I ketv. - 2023-I ketv. | Ribotas konkursas | value 5000000 (246099). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/246099?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-27.  
  **Happened** 2023-02-01, 5 days later: Valstybės įmonė Lietuvos oro uostai, Projektavimo ir su projekto parengimu susijusios paslaugos. [ted:66174-2023](https://ted.europa.eu/en/notice/-/detail/66174-2023)
- **Saw** 2023-03-15: Šilutės rajono savivaldybės administracija, Šilutės r. sav. vietinės reikšmės kelių (gatvių), automobilių stovėjimo aikštelių, tiltų, pėsčiųjų ir dviračių takų techninė priežiūra | CPV 71600000 | planned start: 2023-II ketv. - 2023-II ketv. | Atviras konkursas | value 84298 (269218). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/269218?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-14.  
  **Happened** 2023-03-29, 14 days later: Šilutės rajono savivaldybės administracija, Šilutės rajono savivaldybės vietinės reikšmės kelių (gatvių), tiltų, pėsčiųjų ir dviračių takų techninės priežiūros paslaugos. [ted:186383-2023](https://ted.europa.eu/en/notice/-/detail/186383-2023)
- **Saw** 2024-07-04: Viešoji įstaiga "Plačiajuostis internetas", Techninės priežiūros paslaugos | CPV 71310000 71316000 71356200 | planned start: 2024-III ketv. - 2024-IV ketv. | Atviras konkursas | value  (338850). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/338850?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-07-04.  
  **Happened** 2025-03-24, 263 days later: Viešoji įstaiga "Plačiajuostis internetas" PV, Techninės priežiūros paslaugos. [ted:187415-2025](https://ted.europa.eu/en/notice/-/detail/187415-2025)
- **Saw** 2024-11-25: Jurbarko rajono savivaldybės administracija, Gyvenamųjų namų kvartalo tarp Kęstučio, Žemaitės, Gedimino ir Algirdo gatvių viešųjų erdvių ir inžinerinių tinklų infrastruktūros naujos statybos ir rekonstravimo techninis darbo projektas | CPV 71220000 | planned start: 2024-I ketv. - 2024-IV ketv. | Atviras konkursas | value - (315107). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/315107?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for design and engineering (CPV 71), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-11-25.  
  **Happened** 2025-05-13, 169 days later: Jurbarko rajono savivaldybės administracija, Gyvenamųjų namų kvartalo tarp Kęstučio, Žemaitės, Gedimino ir Algirdo g. Jurbarko m. projekto parengimo ir projekto vykdymo priežiūros paslaugos. [ted:303851-2025](https://ted.europa.eu/en/notice/-/detail/303851-2025)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235304); 2023-05-22 Lietuvos bankas (246345); 2024-03-04 Akmenės rajono savivaldybės administracija (317955).
Tenders with no signal (misses): [ted:825464-2026](https://ted.europa.eu/en/notice/-/detail/825464-2026) 2026-11-27; [ted:825670-2026](https://ted.europa.eu/en/notice/-/detail/825670-2026) 2026-11-27; [ted:826258-2026](https://ted.europa.eu/en/notice/-/detail/826258-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
