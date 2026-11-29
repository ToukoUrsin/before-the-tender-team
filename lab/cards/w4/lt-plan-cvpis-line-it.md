# PROVEN: Lithuania: 2023-2024 plan lines, IT (CPV 30, 48, 72)

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5621 in the file, 5112 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 960 of 5112 (95% interval 18% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 19%; n=5112) |
| Baseline 2: matched organisations without the signal | 0.5% (40 control organisations) |
| Same organisations, same length of time just before the signal | 5.9% |
| Lift over random days | 3.85 (95% interval 3.36 to 4.40) |
| Lift over matched organisations | 37.67 (95% interval 25.47 to 55.71) |
| Lead time (signal to tender) | median 46.0 days; middle half 11.0 to 145.0; 62% at least 30 days ahead (n=960) |
| Real tenders in scope | 3932; caught 1184 (30%); missed 2748 |
| Of those in Viran's dataset | 119 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5112 | 15% (784) | 24% (940 of 3932) | 5.19 |
| balanced | 365 | 5112 | 19% (960) | 30% (1184 of 3932) | 3.85 |
| wide | 540 | 5112 | 20% (1023) | 33% (1287 of 3932) | 3.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5112 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.85 (95% interval 3.36 to 4.40) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 37.67 (95% interval 25.47 to 55.71) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-08: before 18% (630 of 3589), after 22% (330 of 1523)

## Leakage
- Signals with any linked tender: 1089. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 163 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-08: before 18% (630 of 3589), after 22% (330 of 1523). Holds.

## Organisations
- 387 organisations in the signals, 332 found as buyers in the corpus (37 exact name, 4 by name inside name, 10 by key words, 281 by national id); 55 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-04: Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, Tabako atsekamumo sistemos unikalių identifikatorių generavimo ir pateikimo paslaugų viešasis pirkimas | CPV 72300000 | planned start: 2024-I ketv. - 2024-I ketv. | Atviras konkursas | value 1239669 (297988). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/297988?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-03.  
  **Happened** 2024-01-08, 4 days later: Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, Tabako atsekamumo sistemos unikalių identifikatorių generavimo ir pateikimo paslaugų viešasis pirkimas. [ted:10066-2024](https://ted.europa.eu/en/notice/-/detail/10066-2024)
- **Saw** 2024-01-22: Lietuvos Respublikos valstybinė darbo inspekcija, Nešiojamų kompiuterių nuoma | CPV 30200000 | planned start: 2024-I ketv. - 2024-I ketv. | Atviras konkursas | value  (305936). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/305936?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-21.  
  **Happened** 2024-02-02, 11 days later: Lietuvos Respublikos valstybinė darbo inspekcija, Nešiojamų kompiuterių nuoma. [ted:72128-2024](https://ted.europa.eu/en/notice/-/detail/72128-2024)
- **Saw** 2024-03-14: VšĮ Lietuvos nacionalinis radijas ir televizija, Specializuoti kompiuteriai | CPV 30200000 | planned start: 2024-I ketv. - 2024-II ketv. | Atviras konkursas | value  (324327). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/324327?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-14.  
  **Happened** 2024-08-06, 145 days later: VšĮ Lietuvos nacionalinis radijas ir televizija, Darbo stotys. [ted:471709-2024](https://ted.europa.eu/en/notice/-/detail/471709-2024)
- **Saw** 2024-04-18: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Išorinės kokybės kontrolės paslauga | CPV 72225000 | planned start: 2024-II ketv. - 2024-IV ketv. | Atviras konkursas (supaprastintas) | value 7630,00 (333760). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/333760?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-04-18.  
  **Happened** 2024-12-20, 246 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos (PV), Išorinės kokybės kontrolės paslaugos (atviras konkursas). [ted:783386-2024](https://ted.europa.eu/en/notice/-/detail/783386-2024)
- **Saw** 2024-07-25: VĮ Registrų centras, Oracle programinės įrangos licencijos su palaikymu | CPV 48422000 | planned start: 2024-III ketv. - 2024-III ketv. | Atviras konkursas | value  (309042). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/309042?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line for IT (CPV 30, 48, 72), expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-07-25.  
  **Happened** 2024-09-09, 46 days later: VĮ Registrų centras, Oracle programinės įrangos licencijos su palaikymu. [ted:537743-2024](https://ted.europa.eu/en/notice/-/detail/537743-2024)

Signals with no tender (false alarms): 2022-12-30 AB Lietuvos paštas (232071); 2023-05-26 AB Lietuvos paštas (279679); 2024-02-29 Lietuvos Respublikos ryšių reguliavimo tarnyba (316878).
Tenders with no signal (misses): [ted:825771-2026](https://ted.europa.eu/en/notice/-/detail/825771-2026) 2026-11-27; [ted:826360-2026](https://ted.europa.eu/en/notice/-/detail/826360-2026) 2026-11-27; [ted:826553-2026](https://ted.europa.eu/en/notice/-/detail/826553-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
