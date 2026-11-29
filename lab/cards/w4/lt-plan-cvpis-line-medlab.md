# PROVEN: Lithuania: 2023-2024 plan lines, medical and laboratory (CPV 33, 38)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 7209 in the file, 6968 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 2265 of 6968 (95% interval 31% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 33%; n=6968) |
| Baseline 2: matched organisations without the signal | 0.9% (43 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.82 (95% interval 1.71 to 1.93) |
| Lift over matched organisations | 36.72 (95% interval 28.58 to 47.18) |
| Lead time (signal to tender) | median 48.0 days; middle half 16.0 to 123.0; 62% at least 30 days ahead (n=2265) |
| Real tenders in scope | 6058; caught 2324 (38%); missed 3734 |
| Of those in Viran's dataset | 193 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6968 | 28% (1922) | 30% (1827 of 6058) | 2.24 |
| balanced | 365 | 6968 | 33% (2265) | 38% (2324 of 6058) | 1.82 |
| wide | 540 | 6968 | 35% (2422) | 44% (2653 of 6058) | 1.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6968 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 31% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.82 (95% interval 1.71 to 1.93) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 36.72 (95% interval 28.58 to 47.18) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-12: before 32% (1568 of 4908), after 34% (697 of 2060)

## Leakage
- Signals with any linked tender: 2568. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 329 (14%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-12: before 32% (1568 of 4908), after 34% (697 of 2060). Holds.

## Organisations
- 293 organisations in the signals, 245 found as buyers in the corpus (33 exact name, 1 by name inside name, 22 by key words, 189 by national id); 48 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-16: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Peties sąnario implantai rotatorių lateralinei eilei fiksuoti | CPV 33184100 | planned start: 2023-I ketv. - 2023-II ketv. | Atviras konkursas | value  (241436). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/241436?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-16.  
  **Happened** 2023-02-01, 16 days later: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Peties sąnario implantai (Nr. 7750). [ted:64398-2023](https://ted.europa.eu/en/notice/-/detail/64398-2023)
- **Saw** 2023-01-31: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Vaistiniai preparatai (6099) | CPV 33600000 | planned start: 2023-I ketv. - 2023-I ketv. | Atviras konkursas | value 470890 (246861). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/246861?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-01-31.  
  **Happened** 2023-03-20, 48 days later: VšĮ Vilniaus universiteto ligoninė Santaros klinikos, Vaistinių preparatų (chirurginių klijų) pirkimas Nr. 6085. [ted:164708-2023](https://ted.europa.eu/en/notice/-/detail/164708-2023)
- **Saw** 2023-02-02: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Stemplės stentai Nr. 8022 | CPV 33184100 | planned start: 2023-I ketv. - 2023-II ketv. | Atviras konkursas (supaprastintas) | value  (247389). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/247389?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-02-02.  
  **Happened** 2023-09-29, 239 days later: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Endoskopiniai stentai (Nr.7585-3). [ted:589176-2023](https://ted.europa.eu/en/notice/-/detail/589176-2023)
- **Saw** 2023-08-09: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Skysčių valdymo sistemos su automatinėmis infuzinėmis pompomis | CPV 33194110 | planned start: 2023-III ketv. - 2023-IV ketv. | Atviras konkursas | value 221652,89 (283812). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/283812?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-08-08.  
  **Happened** 2023-08-14, 5 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Skysčių valdymo sistemos su automatinėmis infuzinėmis pompomis. [ted:495540-2023](https://ted.europa.eu/en/notice/-/detail/495540-2023)
- **Saw** 2024-03-15: Vilniaus universitetas, Laboratoriniai reagentai | CPV 33696500 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas (supaprastintas) | value  (329136). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/329136?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for medical and laboratory (CPV 33, 38), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-15.  
  **Happened** 2024-07-16, 123 days later: Vilniaus universitetas, Laboratoriniams tyrimams skirtų reagentų ir kitų prekių pirkimas GMC2526, GMC2702. [ted:425333-2024](https://ted.europa.eu/en/notice/-/detail/425333-2024)

Signals with no tender (false alarms): 2023-01-02 Valstybės įmonė Ignalinos atominė elektrinė (235664); 2023-07-19 Viešoji įstaiga Druskininkų ligoninė (283166); 2024-02-27 Jurbarko rajono savivaldybės administracija (316604).
Tenders with no signal (misses): [ted:825153-2026](https://ted.europa.eu/en/notice/-/detail/825153-2026) 2026-11-27; [ted:826088-2026](https://ted.europa.eu/en/notice/-/detail/826088-2026) 2026-11-27; [ted:826240-2026](https://ted.europa.eu/en/notice/-/detail/826240-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
