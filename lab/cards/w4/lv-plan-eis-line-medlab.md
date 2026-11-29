# PROVEN: Latvia: EIS procurement plan lines, medical and laboratory (CPV 33, 38)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line for medical and laboratory (CPV 33, 38) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3474 in the file, 2537 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 446 of 2537 (95% interval 16% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 99%; n=2532) |
| Baseline 2: matched organisations without the signal | 87% (83 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.02 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.12 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 618 codes ever seen in a notice |
| Lead time (signal to tender) | median 66.0 days; middle half 26.0 to 168.0; 71% at least 30 days ahead (n=446) |
| Real tenders in scope | 6566; caught 579 (8.8%); missed 5987 |
| Of those in Viran's dataset | 65 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3301 | 13% (436) | 6.8% (443 of 6566) | 1.04 |
| balanced | 365 | 2537 | 18% (446) | 8.8% (579 of 6566) | 1.02 |
| wide | 540 | 2404 | 18% (426) | 9.0% (593 of 6566) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2537 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 16% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 606 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.02 to 1.03) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3474 of 3474 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 66.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-10: before 18% (312 of 1778), after 18% (134 of 759)

## Leakage
- Signals with any linked tender: 606. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 31 (7.0%). Signals dated by an archive copy or an estimate: 3474. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 618; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 12.

## Out of time
- cut 2025-01-10: before 18% (312 of 1778), after 18% (134 of 759). Holds.

## Organisations
- 186 organisations in the signals, 186 found as buyers in the corpus (186 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-31: Jūrmalas slimnīca, REAĢENTU NODROŠINĀJUMS AR APVIENOTO BIOĶĪMIJAS-IMŪNĶĪMIJAS ANALIZATORU SIA ”JŪRMALAS SLIMNĪCA” KLĪNISKI DIAGNOSTISKĀS  LABORATORIJAS VAJADZĪBĀM | CPV 33696500-0 Laboratorijas reaģenti, 33140000-3 Medicīnas palī | planned: 2023, 1 quarter | Public Procurement Law, Open competition, Terminated (PROCUREMENTPLAN/VIEW/62144). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/62144)  
  **Predicted** If a Latvian buyer publishes a line for medical and laboratory (CPV 33, 38) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-01-31.  
  **Happened** 2023-02-13, 13 days later: Jūrmalas slimnīca, REAĢENTU NODROŠINĀJUMS AR APVIENOTO BIOĶĪMIJAS-IMŪNĶĪMIJAS ANALIZATORU SIA ”JŪRMALAS SLIMNĪCA” KLĪNISKI DIAGNOSTISKĀS  LABORATORIJAS VAJADZĪBĀM. [eis:95315](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/95315)
- **Saw** 2023-02-01: Neatliekamās medicīniskās palīdzības dienests, Par tiesībām piegādāt vienreizējās lietošanas materiālus specializētās neatliekamās medicīniskās palīdzības nodrošināšanai | CPV 33141000-0 Vienreizlietojamie medicīnas neķīmiskie palīgmate | planned: 2023, 2 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/62287). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/62287)  
  **Predicted** If a Latvian buyer publishes a line for medical and laboratory (CPV 33, 38) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-02-01.  
  **Happened** 2023-07-19, 168 days later: Neatliekamās medicīniskās palīdzības dienests, Par tiesībām piegādāt vienreizējās lietošanas materiālus specializētās NMP nodrošināšanai. [eis:104122](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/104122)
- **Saw** 2023-02-23: NBS Nodrošinājuma pavēlniecība, Vakcīnu iegāde | CPV 33651600-4 Vakcīnas | planned: 2023, 1 quarter | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/63376). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/63376)  
  **Predicted** If a Latvian buyer publishes a line for medical and laboratory (CPV 33, 38) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-02-23.  
  **Happened** 2023-04-30, 66 days later: NBS Nodrošinājuma pavēlniecība, Vakcīnu iegāde. [eis:96516](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/96516)
- **Saw** 2023-03-25: Dobeles un apkārtnes slimnīca, Gužas locītavu endoprotēžu piegāde | CPV 33100000-1 Medicīniskās ierīces | planned: 2023, April | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/65528). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/65528)  
  **Predicted** If a Latvian buyer publishes a line for medical and laboratory (CPV 33, 38) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-03-24.  
  **Happened** 2023-04-20, 26 days later: Dobeles un apkārtnes slimnīca, Gūžas locītavu endoprotēžu piegāde. [eis:99917](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/99917)
- **Saw** 2024-04-19: Liepājas reģionālā slimnīca, Ķirurģisko šujamo materiālu piegāde | CPV 33100000-1 Medicīniskās ierīces, 33141121-4 Ķirurģiskās šūša | planned: 2024, 4 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/79902). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/79902)  
  **Predicted** If a Latvian buyer publishes a line for medical and laboratory (CPV 33, 38) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-04-19.  
  **Happened** 2024-12-24, 249 days later: Liepājas reģionālā slimnīca, Ķirurģisko šujamo materiālu piegāde. [eis:137557](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/137557)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/60004); 2023-12-23 Meža pētīšanas stacija (PROCUREMENTPLAN/VIEW/71911); 2024-12-29 Valsts ieņēmumu dienests (PROCUREMENTPLAN/VIEW/83361).
Tenders with no signal (misses): [eis:183588](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183588) 2026-11-28; [ted:824896-2026](https://ted.europa.eu/en/notice/-/detail/824896-2026) 2026-11-27; [eis:185320](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/185320) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
