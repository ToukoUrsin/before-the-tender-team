# PROVEN: Latvia: EIS procurement plan lines, construction works (CPV 45)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line for construction works (CPV 45) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6594 in the file, 4446 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 1044 of 4446 (95% interval 22% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 99%; n=4421) |
| Baseline 2: matched organisations without the signal | 88% (113 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.12 (95% interval 1.11 to 1.13) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 1451 codes ever seen in a notice |
| Lead time (signal to tender) | median 41.0 days; middle half 12.0 to 104.0; 58% at least 30 days ahead (n=1044) |
| Real tenders in scope | 12669; caught 1396 (11%); missed 11273 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6280 | 19% (1189) | 9.9% (1254 of 12669) | 1.05 |
| balanced | 365 | 4446 | 23% (1044) | 11% (1396 of 12669) | 1.04 |
| wide | 540 | 4287 | 23% (985) | 11% (1412 of 12669) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4446 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 22% to 25% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1440 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.04) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 6594 of 6594 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 41.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 22% (701 of 3119), after 26% (343 of 1327)

## Leakage
- Signals with any linked tender: 1440. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 198 (19%). Signals dated by an archive copy or an estimate: 6594. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1451; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 11.

## Out of time
- cut 2025-01-07: before 22% (701 of 3119), after 26% (343 of 1327). Holds.

## Organisations
- 286 organisations in the signals, 284 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-12: Aizkraukles novada pašvaldība, Tilta pār Lauces upi uz autoceļa Šķitiņi – Stalāni pārbūve | CPV 45000000-7 Celtniecības darbi. | planned: 2023, 3 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/60842). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/60842)  
  **Predicted** If a Latvian buyer publishes a line for construction works (CPV 45) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-01-12.  
  **Happened** 2023-07-25, 194 days later: Aizkraukles novada pašvaldība, Tilta pār Lauces upi uz autoceļa Šķitiņi – Stalāni pārbūve. [eis:105599](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/105599)
- **Saw** 2023-03-10: Aizkraukles novada pašvaldība, Ceļa “Bilstiņi– Atradze” seguma atjaunošana, Kokneses pagastā | CPV 45233220-7 Ceļu seguma būvdarbi | planned: 2023, 1 quarter | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/64523). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/64523)  
  **Predicted** If a Latvian buyer publishes a line for construction works (CPV 45) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-03-09.  
  **Happened** 2023-03-22, 12 days later: Aizkraukles novada pašvaldība, Ceļa “Bilstiņi– Atradze” seguma atjaunošana, Kokneses pagastā. [eis:97478](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/97478)
- **Saw** 2023-03-23: Dobeles novada pašvaldība, Auces pilsētas pārvaldes ēkas daļas pārbūve | CPV 45000000-7 Celtniecības darbi. | planned: 2023, 2 quarters | Public Procurement Law, Open competition, Discontinued (PROCUREMENTPLAN/VIEW/65218). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/65218)  
  **Predicted** If a Latvian buyer publishes a line for construction works (CPV 45) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-03-22.  
  **Happened** 2023-07-05, 104 days later: Dobeles novada pašvaldība, Auces pilsētas pārvaldes ēkas daļas pārbūve. [eis:104384](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/104384)
- **Saw** 2024-03-20: Jelgavas valstspilsētas pašvaldība, Lietus ūdens novades sistēmas pārbūve Kļavu ielas posmā, Jelgavā (PIL) | CPV 45232440-8 Notekūdeņu cauruļvadu izbūves darbi, 45231300-8 Ū | planned: 2024, 2 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/78212). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/78212)  
  **Predicted** If a Latvian buyer publishes a line for construction works (CPV 45) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-03-20.  
  **Happened** 2024-04-30, 41 days later: Jelgavas valstspilsētas pašvaldība, Lietus ūdens novades sistēmas pārbūve Kļavu ielas posmā, Jelgavā. [eis:122481](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/122481)
- **Saw** 2025-03-29: Krāslavas novada pašvaldība, Estrādes nojumes konstrukciju demontāža Krāslavā | CPV 45000000-7 Celtniecības darbi., 45223210-1 Tērauda konstrukc | planned: 2025, 2 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/91051). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/91051)  
  **Predicted** If a Latvian buyer publishes a line for construction works (CPV 45) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-03-29.  
  **Happened** 2025-04-01, 3 days later: Krāslavas novada pašvaldība, Estrādes nojumes konstrukciju demontāža Krāslavā. [eis:144174](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/144174)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/60007); 2023-11-09 "Sadales tīkls" AS (PROCUREMENTPLAN/VIEW/70641); 2024-11-17 Latvijas Nacionālā opera un balets VSIA (PROCUREMENTPLAN/VIEW/82438).
Tenders with no signal (misses): [ted:825712-2026](https://ted.europa.eu/en/notice/-/detail/825712-2026) 2026-11-27; [ted:826849-2026](https://ted.europa.eu/en/notice/-/detail/826849-2026) 2026-11-27; [eis:186522](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/186522) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
