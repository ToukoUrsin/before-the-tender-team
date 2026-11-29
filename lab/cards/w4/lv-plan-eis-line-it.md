# PROVEN: Latvia: EIS procurement plan lines, IT (CPV 30, 48, 72)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line for IT (CPV 30, 48, 72) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2616 in the file, 1914 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 353 of 1914 (95% interval 17% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 95%; n=1907) |
| Baseline 2: matched organisations without the signal | 77% (74 control organisations) |
| Same organisations, same length of time just before the signal | 92% |
| Lift over random days | 1.07 (95% interval 1.05 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.24 (95% interval 1.21 to 1.28) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 505 codes ever seen in a notice |
| Lead time (signal to tender) | median 88.0 days; middle half 33.0 to 181.0; 78% at least 30 days ahead (n=353) |
| Real tenders in scope | 3924; caught 445 (11%); missed 3479 |
| Of those in Viran's dataset | 44 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2472 | 13% (321) | 8.3% (327 of 3924) | 1.08 |
| balanced | 365 | 1914 | 18% (353) | 11% (445 of 3924) | 1.07 |
| wide | 540 | 1801 | 20% (354) | 12% (466 of 3924) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1914 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 17% to 20% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 502 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.07 (95% interval 1.05 to 1.09) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2616 of 2616 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-04: before 18% (249 of 1353), after 19% (104 of 561)

## Leakage
- Signals with any linked tender: 502. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 33 (9.3%). Signals dated by an archive copy or an estimate: 2616. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 505; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2025-01-04: before 18% (249 of 1353), after 19% (104 of 561). Holds.

## Organisations
- 260 organisations in the signals, 258 found as buyers in the corpus (258 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-03: "Latvijas gaisa satiksme", VAS, RAD, SIAE microelettonica un Symmetricom datu pārraides aparatūras  servisa atbalsts | CPV 72261000-2 Programmatūras atbalsta pakalpojumi | planned: 2023, 3 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/60016). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/60016)  
  **Predicted** If a Latvian buyer publishes a line for IT (CPV 30, 48, 72) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-01-03.  
  **Happened** 2023-10-02, 272 days later: 'Latvijas gaisa satiksme', VAS, RAD, SIAE microelettonica, PacketLight un Microsemi (Symmetricom) datu pārraides aparatūras un programmnodrošinājuma servisa atbalsts (pakalpojuma termiņš - 48 mēneši). [eis:109543](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/109543)
- **Saw** 2024-04-04: Vidzemes slimnīca, Instrumentu apstrādes digitalizācijas sistēma | CPV 48000000-8 Programmatūras pakotne un informācijas sistēmas. | planned: 2024, 2 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/79384). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/79384)  
  **Predicted** If a Latvian buyer publishes a line for IT (CPV 30, 48, 72) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-04-04.  
  **Happened** 2024-04-11, 7 days later: Vidzemes slimnīca, Instrumentu apstrādes digitalizācijas programma un aprīkojums. [eis:121320](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/121320)
- **Saw** 2025-01-04: "Latvijas gaisa satiksme", VAS, SIA ''METRUM'' sistēmu/licenču  uzturēšanu | CPV 72261000-2 Programmatūras atbalsta pakalpojumi | planned: 2025, 1 quarter | Public Procurement Law, Sarunu procedūra, Contracted (PROCUREMENTPLAN/VIEW/83728). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/83728)  
  **Predicted** If a Latvian buyer publishes a line for IT (CPV 30, 48, 72) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-01-04.  
  **Happened** 2025-02-06, 33 days later: ''Latvijas gaisa satiksme'', VAS, SIA ''METRUM'' sistēmu/licenču uzturēšana. [eis:140118](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/140118)
- **Saw** 2025-01-09: Rīgas Stradiņa universitāte, Īsziņu (SMS) sūtīšanas pakalpojuma iegāde Rīgas Stradiņa universitātes vajadzībām | CPV 72230000-6 Klienta vajadzībām pielāgotas programmatūras izst | planned: 2025, 1 quarter | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/84070). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/84070)  
  **Predicted** If a Latvian buyer publishes a line for IT (CPV 30, 48, 72) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-01-09.  
  **Happened** 2025-04-07, 88 days later: Rīgas Stradiņa universitāte, Īsziņu (SMS) sūtīšanas pakalpojuma iegāde Rīgas Stradiņa universitātes vajadzībām. [eis:141076](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/141076)
- **Saw** 2025-01-10: Elektroniskie sakari, Numerācijas datu bāzes uzturēšanas pakalpojumi | CPV 72267000-4 Programmatūras uzturēšanas un labošanas pakalpoju | planned: 2025, 3 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/84238). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/84238)  
  **Predicted** If a Latvian buyer publishes a line for IT (CPV 30, 48, 72) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-01-10.  
  **Happened** 2025-07-10, 181 days later: Elektroniskie sakari, Numerācijas datu bāzes uzturēšanas pakalpojumi. [eis:148273](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/148273)

Signals with no tender (false alarms): 2023-01-03 Veselības inspekcija (PROCUREMENTPLAN/VIEW/59973); 2024-01-09 Valsts izglītības satura centrs (PROCUREMENTPLAN/VIEW/72369); 2024-12-21 "Valsts nekustamie īpašumi" VAS (PROCUREMENTPLAN/VIEW/82985).
Tenders with no signal (misses): [ted:825712-2026](https://ted.europa.eu/en/notice/-/detail/825712-2026) 2026-11-27; [eis:182111](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/182111) 2026-11-27; [eis:185773](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/185773) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
