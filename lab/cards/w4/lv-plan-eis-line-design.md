# PROVEN: Latvia: EIS procurement plan lines, design and engineering (CPV 71)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line for design and engineering (CPV 71) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3928 in the file, 2773 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 618 of 2773 (95% interval 21% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 93% (organisation level; after the signal: 97%; n=2761) |
| Baseline 2: matched organisations without the signal | 88% (93 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.10 (95% interval 1.09 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 861 codes ever seen in a notice |
| Lead time (signal to tender) | median 43.0 days; middle half 12.0 to 118.8; 58% at least 30 days ahead (n=618) |
| Real tenders in scope | 8503; caught 827 (9.7%); missed 7676 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3713 | 18% (681) | 8.4% (715 of 8503) | 1.07 |
| balanced | 365 | 2773 | 22% (618) | 9.7% (827 of 8503) | 1.04 |
| wide | 540 | 2671 | 22% (587) | 9.8% (834 of 8503) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2773 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 21% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 853 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.05) over a baseline of 93%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3928 of 3928 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-21: before 23% (448 of 1969), after 21% (170 of 804)

## Leakage
- Signals with any linked tender: 853. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 115 (19%). Signals dated by an archive copy or an estimate: 3928. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 861; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 8.

## Out of time
- cut 2025-01-21: before 23% (448 of 1969), after 21% (170 of 804). Holds.

## Organisations
- 226 organisations in the signals, 225 found as buyers in the corpus (225 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-14: Latvijas Biozinātņu un tehnoloģiju universitāte, LBTU Centrālā mācību korpusa esošā zemējuma un zibensaizsardzības sistēmas tehniskais novērtējums un projektēšanas uzdevuma izstrāde | CPV 71335000-5 Inženiertehniskā izpēte | planned: 2024, April | Public Procurement Law, Open competition, Discontinued (PROCUREMENTPLAN/VIEW/79813). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/79813)  
  **Predicted** If a Latvian buyer publishes a line for design and engineering (CPV 71) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-04-14.  
  **Happened** 2024-05-27, 43 days later: Latvijas Biozinātņu un tehnoloģiju universitāte, LBTU Centrālā mācību korpusa esošā zemējuma un zibensaizsardzības sistēmas tehniskais novērtējums un projektēšanas uzdevuma izstrāde. [eis:124399](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/124399)
- **Saw** 2024-10-23: Smiltenes novada pašvaldība, Būvdarbu uzraudzība “Ēkas energoefektivitātes uzlabošana Tirgus ielā 5, Apē” | CPV 71247000-1 Būvdarbu uzraudzība | planned: 2024, 4 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/82191). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/82191)  
  **Predicted** If a Latvian buyer publishes a line for design and engineering (CPV 71) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-10-23.  
  **Happened** 2024-11-04, 12 days later: Smiltenes novada pašvaldība, Būvdarbu uzraudzība ''Ēkas energoefektivitātes uzlabošana Tirgus ielā 5, Apē''. [eis:134650](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/134650)
- **Saw** 2025-02-28: Tukuma novada pašvaldība, Būvju tehniskā apsekošana Tukuma nov. | CPV 71631000-0 Tehniskās pārbaudes pakalpojumi | planned: 2025, 3 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/88340). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/88340)  
  **Predicted** If a Latvian buyer publishes a line for design and engineering (CPV 71) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-02-28.  
  **Happened** 2025-09-22, 206 days later: Tukuma novada pašvaldība, Būvju tehniskā apsekošana Tukuma novadā. [eis:156805](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/156805)
- **Saw** 2025-03-06: Rēzeknes novada pašvaldība, Būvprojekta "Rozentovas pamatskolas izglītības programmu īstenošanas vietas ēkas un pieguļošās teritorijas pārbūve" izstrāde un autoruzraudzība | CPV 71220000-6 Arhitektūras projektēšanas pakalpojumi | planned: 2025, March | Public Procurement Law, Open competition, Discontinued (PROCUREMENTPLAN/VIEW/89139). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/89139)  
  **Predicted** If a Latvian buyer publishes a line for design and engineering (CPV 71) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-03-06.  
  **Happened** 2025-07-02, 118 days later: Rēzeknes novada pašvaldība, Būvprojekta ''Rozentovas pamatskolas izglītības programmu īstenošanas vietas ēkas un pieguļošās teritorijas pārbūve'' izstrāde un autoruzraudzība. [eis:151312](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/151312)
- **Saw** 2025-08-08: Valsts aizsardzības militāro objektu un iepirkumu centrs, Būvprojekta izstrāde un autoruzraudzība “Pievedceļa izbūve no valsts autoceļa A5 līdz militārai bāzei “Ceri”, Mārupes pagastā, Mārupes novadā | CPV 71000000-8 Arhitektūras, būvniecības, inženiertehniskie un p | planned: 2025, 3 quarters | Public Procurement Law, Open competition, Discontinued (PROCUREMENTPLAN/VIEW/93144). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/93144)  
  **Predicted** If a Latvian buyer publishes a line for design and engineering (CPV 71) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-08-08.  
  **Happened** 2025-08-11, 3 days later: Valsts aizsardzības militāro objektu un iepirkumu centrs, Būvprojekta izstrāde un autoruzraudzība ''Pievedceļa izbūve no valsts autoceļa A5 līdz militārai bāzei ''Ceri'', Mārupes pagastā, Mārupes novadā''. [eis:153670](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/153670)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/60030); 2023-12-22 "Valsts nekustamie īpašumi" VAS (PROCUREMENTPLAN/VIEW/71768); 2025-01-03 Rīgas namu pārvaldnieks, SIA (PROCUREMENTPLAN/VIEW/83466).
Tenders with no signal (misses): [ted:825176-2026](https://ted.europa.eu/en/notice/-/detail/825176-2026) 2026-11-27; [ted:826849-2026](https://ted.europa.eu/en/notice/-/detail/826849-2026) 2026-11-27; [ted:827870-2026](https://ted.europa.eu/en/notice/-/detail/827870-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
