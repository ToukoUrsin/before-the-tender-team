# PROVEN: Latvia: EIS procurement plan lines (seen before any tender is linked)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 37075 in the file, 26397 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 5448 of 26397 (95% interval 20% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 100%; n=18181) |
| Baseline 2: matched organisations without the signal | 90% (258 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.10 (95% interval 1.10 to 1.11) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 7657 codes ever seen in a notice |
| Lead time (signal to tender) | median 61.0 days; middle half 19.0 to 151.0; 66% at least 30 days ahead (n=5448) |
| Real tenders in scope | 71323; caught 7423 (10%); missed 63900 |
| Of those in Viran's dataset | 136 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 35273 | 16% (5662) | 8.4% (6015 of 71323) | 1.03 |
| balanced | 365 | 26397 | 21% (5448) | 10% (7423 of 71323) | 1.03 |
| wide | 540 | 25196 | 21% (5194) | 11% (7560 of 71323) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 26397 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 20% to 21% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 7595 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.03) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 37075 of 37075 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-09: before 20% (3780 of 18622), after 21% (1668 of 7775)

## Leakage
- Signals with any linked tender: 7595. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 769 (14%). Signals dated by an archive copy or an estimate: 37075. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 7657; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 62.

## Out of time
- cut 2025-01-09: before 20% (3780 of 18622), after 21% (1668 of 7775). Holds.

## Organisations
- 522 organisations in the signals, 516 found as buyers in the corpus (515 exact name, 0 by name inside name, 1 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-22: Elektroniskie sakari, Darbinieku veselības apdrošināšana | CPV 66512200-4 Veselības apdrošināšanas pakalpojumi | planned: 2024, 2 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/71833). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/71833)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-12-21.  
  **Happened** 2024-05-21, 151 days later: Elektroniskie sakari, Darbinieku veselības apdrošināšana. [eis:124018](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/124018)
- **Saw** 2024-01-10: Jūrmalas valstspilsētas pašvaldības iestāde "Pašvaldības īpašumu pārvaldīšanas centrs", Transportlīdzekļu noma Pašvaldības īpašumu pārvaldīšanas centra vajadzībām | CPV 34110000-1 Vieglie automobiļi | planned: 2024, 1 quarter | Public Procurement Law, Open competition, Discontinued (PROCUREMENTPLAN/VIEW/72632). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/72632)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-01-09.  
  **Happened** 2024-01-29, 19 days later: Jūrmalas valstspilsētas pašvaldības iestāde ''Pašvaldības īpašumu pārvaldīšanas centrs'', Transportlīdzekļu noma Pašvaldības īpašumu pārvaldīšanas centra vajadzībām. [eis:116130](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/116130)
- **Saw** 2024-03-12: Balvu novada pašvaldība, Elektroenerģijas piegāde Balvu novada pašvaldības iestādēm | CPV 09310000-5 Elektrība | planned: 2024, 4 quarters | Public Procurement Law, Closed competition, Discontinued (PROCUREMENTPLAN/VIEW/77636). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/77636)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-03-12.  
  **Happened** 2024-11-07, 240 days later: Balvu novada pašvaldība, Elektroenerģijas piegāde Balvu novada pašvaldības iestādēm. [eis:134956](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/134956)
- **Saw** 2025-01-03: "Dobeles komunālie pakalpojumi" SIA, Pretputekļu absorbenta piegāde | CPV 44113900-4 Ceļu uzturēšanas materiāli | planned: 2025, April | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/83432). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/83432)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-01-03.  
  **Happened** 2025-03-05, 61 days later: ''Dobeles komunālie pakalpojumi'' SIA, Pretputekļu absorbenta piegāde. [eis:142244](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/142244)
- **Saw** 2025-10-24: Ventspils valstspilsētas pašvaldības iestāde "Ventspils Komunālā pārvalde", Rotaļu laukumu un āra trenažieru ikgadējā pārbaude, Ventspilī | CPV 71631000-0 Tehniskās pārbaudes pakalpojumi | planned: 2025, 4 quarters | Public Procurement Law, Mazie iepirkumi, Contracted (PROCUREMENTPLAN/VIEW/93937). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/93937)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-10-24.  
  **Happened** 2025-10-28, 4 days later: Ventspils valstspilsētas pašvaldības iestāde ''Ventspils Komunālā pārvalde'', Rotaļu laukumu un āra trenažieru ikgadējā pārbaude, Ventspilī. [eis:159356](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/159356)

Signals with no tender (false alarms): 2023-01-01 Jaunatnes starptautisko programmu aģentūra (PROCUREMENTPLAN/VIEW/59945); 2023-12-20 "Rīgas meži", SIA (PROCUREMENTPLAN/VIEW/71721); 2024-12-21 Rīgas Austrumu klīniskā universitātes slimnīca (PROCUREMENTPLAN/VIEW/82947).
Tenders with no signal (misses): [eis:183588](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183588) 2026-11-28; [ted:824700-2026](https://ted.europa.eu/en/notice/-/detail/824700-2026) 2026-11-27; [ted:824863-2026](https://ted.europa.eu/en/notice/-/detail/824863-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
