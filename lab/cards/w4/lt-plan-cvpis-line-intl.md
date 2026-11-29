# PROVEN: Lithuania: 2023-2024 plan lines planned as an international (EU-threshold) procedure

**Idea.** Lithuanian buyers must publish each planned purchase in the national system before the year starts and when the plan changes; each line names the object, CPV, planned start and procedure.
**Rule.** If a Lithuanian buyer publishes a plan line planned as an international procedure, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Lithuania CVP IS planned procurement list (Planuojami pirkimai), plan years 2023 and 2024, international and simplified purchases

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 22896 in the file, 21359 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 6481 of 21359 (95% interval 30% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 30%; n=20204) |
| Baseline 2: matched organisations without the signal | 0.5% (64 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 3.09 (95% interval 2.95 to 3.23) |
| Lift over matched organisations | 54.60 (95% interval 45.58 to 65.41) |
| Lead time (signal to tender) | median 43.0 days; middle half 11.0 to 117.0; 59% at least 30 days ahead (n=6481) |
| Real tenders in scope | 25789; caught 8146 (32%); missed 17643 |
| Of those in Viran's dataset | 431 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 21359 | 26% (5541) | 25% (6460 of 25789) | 4.12 |
| balanced | 365 | 21359 | 30% (6481) | 32% (8146 of 25789) | 3.09 |
| wide | 540 | 21359 | 32% (6864) | 36% (9154 of 25789) | 2.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21359 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 30% to 31% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.09 (95% interval 2.95 to 3.23) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 54.60 (95% interval 45.58 to 65.41) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-08: before 30% (4497 of 14985), after 31% (1984 of 6374)

## Leakage
- Signals with any linked tender: 7205. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1173 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-08: before 30% (4497 of 14985), after 31% (1984 of 6374). Holds.

## Organisations
- 841 organisations in the signals, 564 found as buyers in the corpus (80 exact name, 7 by name inside name, 46 by key words, 431 by national id); 277 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-14: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Mokymų organizavimo ir vykdymo paslaugos | CPV 80500000 | planned start: 2023-II ketv. - 2023-IV ketv. | Atviras konkursas | value 19000,00 (238353). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/238353?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line planned as an international procedure, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-09-13.  
  **Happened** 2023-09-25, 11 days later: Lietuvos sveikatos mokslų universiteto ligoninė Kauno klinikos, Mokymų organizavimo ir vykdymo paslaugos. [ted:574741-2023](https://ted.europa.eu/en/notice/-/detail/574741-2023)
- **Saw** 2024-01-22: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Baldai | CPV 39150000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value  (304776). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/304776?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line planned as an international procedure, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-21.  
  **Happened** 2024-08-29, 220 days later: VšĮ Respublikinė Vilniaus universitetinė ligoninė, Baldai (Nr. 8676-1, Nr. 8676-2). [ted:517618-2024](https://ted.europa.eu/en/notice/-/detail/517618-2024)
- **Saw** 2024-04-25: Zarasų rajono savivaldybės administracija, Zarasų rajono gatvių techninių darbo projektų parengimo paslaugos | CPV 71320000 | planned start: 2024-II ketv. - 2024-II ketv. | Atviras konkursas | value 37190,08 (334418). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/334418?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line planned as an international procedure, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-04-25.  
  **Happened** 2024-04-29, 4 days later: Zarasų rajono savivaldybės administracija, Zarasų rajono gatvių techninių darbo projektų parengimo paslaugos. [ted:254935-2024](https://ted.europa.eu/en/notice/-/detail/254935-2024)
- **Saw** 2024-07-13: Savivaldybės įmonė ,,Kaišiadorių paslaugos", Elektriniai autobusai | CPV 34144910 | planned start: 2023-III ketv. - 2023-IV ketv. | Atviras konkursas | value 230000,00 (339218). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/339218?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line planned as an international procedure, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-07-13.  
  **Happened** 2024-11-07, 117 days later: Savivaldybės įmonė ,,Kaišiadorių paslaugos", NAUJI ELEKTRINIAI AUTOBUSAI. [ted:677934-2024](https://ted.europa.eu/en/notice/-/detail/677934-2024)
- **Saw** 2024-11-11: Akcinė bendrovė 'REGITRA', Praktinio egzamino vaizdo ir garso duomenų tvarkymo sprendimas | CPV 30237240 35125300 48328000 | planned start: 2024-II ketv. - 2024-IV ketv. | Atviras konkursas | value - (334748). [source](https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/Details/334748?type=1)  
  **Predicted** If a Lithuanian buyer publishes a plan line planned as an international procedure, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-11-11.  
  **Happened** 2024-12-24, 43 days later: Akcinė bendrovė Regitra, Praktikos egzamino vaizdo ir garso duomenų tvarkymo sprendimo pirkimas (Tarptautinis pirkimas). [ted:793776-2024](https://ted.europa.eu/en/notice/-/detail/793776-2024)

Signals with no tender (false alarms): 2022-12-29 Uždaroji akcinė bendrovė "Plungės šilumos tinklai" (234510); 2023-05-30 Greitosios medicinos pagalbos tarnyba (279846); 2024-03-01 Viešoji įstaiga Lietuvos sveikatos mokslų universiteto Kauno ligoninė (317664).
Tenders with no signal (misses): [ted:824564-2026](https://ted.europa.eu/en/notice/-/detail/824564-2026) 2026-11-27; [ted:824789-2026](https://ted.europa.eu/en/notice/-/detail/824789-2026) 2026-11-27; [ted:825049-2026](https://ted.europa.eu/en/notice/-/detail/825049-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
