# PROVEN: Latvia: EIS procurement plan lines for medical and laboratory supplies and equipment (CPV 33 and 38), matched by buyer + CPV + title words

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3474 in the file, 2537 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 1205 of 2537 (95% interval 46% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 47%; n=2534) |
| Baseline 2: matched organisations without the signal | 2.3% (83 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 2.20 (95% interval 2.02 to 2.40) |
| Lift over matched organisations | 20.61 (95% interval 15.94 to 26.63) |
| Lead time (signal to tender) | median 77.0 days; middle half 30.0 to 162.0; 75% at least 30 days ahead (n=1205) |
| Real tenders in scope | 6566; caught 2584 (39%); missed 3982 |
| Of those in Viran's dataset | 65 in scope, 17 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3301 | 36% (1198) | 29% (1895 of 6566) | 2.60 |
| balanced | 365 | 2537 | 48% (1205) | 39% (2584 of 6566) | 2.20 |
| wide | 540 | 2404 | 50% (1212) | 42% (2782 of 6566) | 1.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2537 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 46% to 49% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.20 (95% interval 2.02 to 2.40) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.61 (95% interval 15.94 to 26.63) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3474 of 3474 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-10: before 47% (839 of 1778), after 48% (366 of 759)

## Leakage
- Signals with any linked tender: 1688. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 73 (6.1%). Signals dated by an archive copy or an estimate: 3474. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-10: before 47% (839 of 1778), after 48% (366 of 759). Holds.

## Organisations
- 186 organisations in the signals, 186 found as buyers in the corpus (186 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-09: Paula Stradiņa klīniskā universitātes slimnīca, Vienreizlietojamu slēgtās atšķaidīšanas piederumu piegāde | CPV 33000000-0 Medicīniskās ierīces, ārstniecības vielas un pers | planned: 2023, 4 quarters (PROCUREMENTPLAN/VIEW/69712). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/69712)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-09-08.  
  **Happened** 2023-10-09, 30 days later: Paula Stradiņa klīniskā universitātes slimnīca, Vienreizlietojamu slēgtās atšķaidīšanas piederumu piegāde. [eis:109665](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/109665)
- **Saw** 2023-10-18: Valsts policija, Operāciju un mācību vadības inventāra komplekta pirmās palīdzības sniegšanai iegāde | CPV 33141623-3 Pirmās palīdzības komplekti | planned: 2023, 4 quarters (PROCUREMENTPLAN/VIEW/70198). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/70198)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-10-17.  
  **Happened** 2023-10-31, 13 days later: Valsts policija, Operāciju un mācību vadības inventāra komplekta pirmās palīdzības sniegšanai iegāde. [eis:110999](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/110999)
- **Saw** 2023-10-26: "Bērnu klīniskā universitātes slimnīca" VSIA, NMPON, Jaunā korpusa aprīkojums | CPV 33100000-1 Medicīniskās ierīces | planned: 2023, October (PROCUREMENTPLAN/VIEW/70402). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/70402)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-10-25.  
  **Happened** 2024-01-11, 77 days later: ''Bērnu klīniskā universitātes slimnīca'' VSIA, AVAD un NMPON jaunā korpusa specializēto darba vietu iegāde. [eis:114468](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/114468)
- **Saw** 2024-04-19: Liepājas reģionālā slimnīca, Ķirurģisko šujamo materiālu piegāde | CPV 33100000-1 Medicīniskās ierīces, 33141121-4 Ķirurģiskās šūša | planned: 2024, 4 quarters (PROCUREMENTPLAN/VIEW/79902). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/79902)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-04-19.  
  **Happened** 2024-12-24, 249 days later: Liepājas reģionālā slimnīca, Ķirurģisko šujamo materiālu piegāde. [eis:137557](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/137557)
- **Saw** 2025-01-09: Rīgas Stradiņa universitāte, Laboratorijas iekārtu un aprīkojuma iegāde - 3.kārta | CPV 38000000-5 Laboratorijas, optiskās un precīzijas ierīces (iz | planned: 2025, 2 quarters (PROCUREMENTPLAN/VIEW/84184). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/84184)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-01-09.  
  **Happened** 2025-06-20, 162 days later: Rīgas Stradiņa universitāte, Laboratorijas iekārtu un aprīkojuma iegāde Šūnu laboratorijai. [ted:401617-2025](https://ted.europa.eu/en/notice/-/detail/401617-2025)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/60004); 2023-11-16 Daugavpils reģionālā slimnīca (PROCUREMENTPLAN/VIEW/71128); 2024-12-11 Rīgas Austrumu klīniskā universitātes slimnīca (PROCUREMENTPLAN/VIEW/82788).
Tenders with no signal (misses): [eis:183588](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183588) 2026-11-28; [ted:824896-2026](https://ted.europa.eu/en/notice/-/detail/824896-2026) 2026-11-27; [eis:185320](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/185320) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
