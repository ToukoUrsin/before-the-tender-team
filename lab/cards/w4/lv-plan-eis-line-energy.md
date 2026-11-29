# PROVEN: Latvia: EIS procurement plan lines, energy (CPV 09, 31, 65)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line for energy (CPV 09, 31, 65) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1981 in the file, 1463 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 291 of 1463 (95% interval 18% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 96%; n=1449) |
| Baseline 2: matched organisations without the signal | 79% (97 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.06 (95% interval 1.04 to 1.08) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.19 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 403 codes ever seen in a notice |
| Lead time (signal to tender) | median 76.0 days; middle half 24.0 to 173.0; 71% at least 30 days ahead (n=291) |
| Real tenders in scope | 4635; caught 382 (8.2%); missed 4253 |
| Of those in Viran's dataset | 17 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1898 | 15% (290) | 6.4% (295 of 4635) | 1.11 |
| balanced | 365 | 1463 | 20% (291) | 8.2% (382 of 4635) | 1.06 |
| wide | 540 | 1411 | 19% (270) | 8.3% (383 of 4635) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1463 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 22% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 400 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.06 (95% interval 1.04 to 1.08) over a baseline of 91%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1981 of 1981 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 76.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-03: before 20% (205 of 1035), after 20% (86 of 428)

## Leakage
- Signals with any linked tender: 400. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 36 (12%). Signals dated by an archive copy or an estimate: 1981. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 403; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2025-01-03: before 20% (205 of 1035), after 20% (86 of 428). Holds.

## Organisations
- 317 organisations in the signals, 316 found as buyers in the corpus (315 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-11: "Rīgas nami", SIA, Degvielas iegāde | CPV 09100000-0 Degvielas | planned: 2024, January | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/72715). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/72715)  
  **Predicted** If a Latvian buyer publishes a line for energy (CPV 09, 31, 65) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-01-10.  
  **Happened** 2024-01-17, 6 days later: ''Rīgas nami'', SIA, Degvielas iegāde. [eis:115236](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/115236)
- **Saw** 2024-01-24: Ārlietu ministrija, Elektroenerģija (VNĪ izveidotās DIS ietvaros, slēgta konkursa 2.posms) | CPV 09310000-5 Elektrība | planned: 2024, September | Public Procurement Law, Closed competition, Contracted (PROCUREMENTPLAN/VIEW/74169). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/74169)  
  **Predicted** If a Latvian buyer publishes a line for energy (CPV 09, 31, 65) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-01-23.  
  **Happened** 2024-09-24, 244 days later: Ārlietu ministrija, Elektroenerģijas iegāde Ārlietu ministrijas vajadzībām dinamiskās iepirkumu sistēmas ietvaros. [eis:131671](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/131671)
- **Saw** 2024-03-03: Dobeles novada pašvaldība, Marķētās dīzeļdegvielas piegāde SIA "Rehabilitācijas centrs "Tērvete"" apkures vajadzībām | CPV 09134200-9 Dīzeļdegviela | planned: 2024, 2 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/76943). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/76943)  
  **Predicted** If a Latvian buyer publishes a line for energy (CPV 09, 31, 65) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-03-03.  
  **Happened** 2024-08-23, 173 days later: Dobeles novada pašvaldība, Marķētās dīzeļdegvielas piegāde apkures nodrošināšanai SIA RC ''Tērvete''. [eis:130300](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/130300)
- **Saw** 2024-06-08: Krāslavas novada Izglītības pārvalde, Degvielas | CPV 09100000-0 Degvielas | planned: 2024, 1 quarter | Public Procurement Law, Mazie iepirkumi, Discontinued (PROCUREMENTPLAN/VIEW/80681). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/80681)  
  **Predicted** If a Latvian buyer publishes a line for energy (CPV 09, 31, 65) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-06-08.  
  **Happened** 2024-07-01, 23 days later: Krāslavas novada Izglītības pārvalde, Degvielas iegāde degvielas uzpildes stacijās. [eis:126831](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/126831)
- **Saw** 2024-07-04: Valsts aizsardzības loģistikas un iepirkumu centrs, Barošanas elementu iegāde | CPV 31440000-2 Baterijas | planned: 2024, 3 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/80966). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/80966)  
  **Predicted** If a Latvian buyer publishes a line for energy (CPV 09, 31, 65) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-07-04.  
  **Happened** 2024-09-18, 76 days later: Valsts aizsardzības loģistikas un iepirkumu centrs, Barošanas elementu iegāde. [eis:126196](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/126196)

Signals with no tender (false alarms): 2023-01-03 Veselības inspekcija (PROCUREMENTPLAN/VIEW/59984); 2023-07-20 Latvijas Nacionālā bibliotēka (PROCUREMENTPLAN/VIEW/69029); 2024-09-06 "Sadales tīkls" AS (PROCUREMENTPLAN/VIEW/81680).
Tenders with no signal (misses): [eis:186906](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/186906) 2026-11-27; [ted:823362-2026](https://ted.europa.eu/en/notice/-/detail/823362-2026) 2026-11-26; [ted:823913-2026](https://ted.europa.eu/en/notice/-/detail/823913-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
