# PROVEN: Latvia: EIS procurement plan lines for IT (CPV 48, 72 and 30), matched by buyer + CPV + title words

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2616 in the file, 1911 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 601 of 1911 (95% interval 29% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 31%; n=1911) |
| Baseline 2: matched organisations without the signal | 0.4% (74 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 2.92 (95% interval 2.53 to 3.38) |
| Lift over matched organisations | 76.14 (95% interval 37.85 to 153.18) |
| Lead time (signal to tender) | median 81.0 days; middle half 27.0 to 193.0; 74% at least 30 days ahead (n=601) |
| Real tenders in scope | 3924; caught 1179 (30%); missed 2745 |
| Of those in Viran's dataset | 44 in scope, 10 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2469 | 22% (532) | 21% (839 of 3924) | 3.46 |
| balanced | 365 | 1911 | 31% (601) | 30% (1179 of 3924) | 2.92 |
| wide | 540 | 1798 | 34% (603) | 32% (1275 of 3924) | 2.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1911 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 29% to 34% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.92 (95% interval 2.53 to 3.38) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 76.14 (95% interval 37.85 to 153.18) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2616 of 2616 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 81.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-04: before 32% (427 of 1350), after 31% (174 of 561)

## Leakage
- Signals with any linked tender: 845. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 60 (10%). Signals dated by an archive copy or an estimate: 2616. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-04: before 32% (427 of 1350), after 31% (174 of 561). Holds.

## Organisations
- 260 organisations in the signals, 258 found as buyers in the corpus (258 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-03: LR Pilsonības un migrācijas lietu pārvalde IeM, Attālinātās tiešsaistes iestāšanās rindā funkcionalitātes nodrošināšana un tehniskais atbalsts, izmantojot mobilo aplikāciju (iOS, Android) vienam gadam | CPV 72267000-4 Programmatūras uzturēšanas un labošanas pakalpoju | planned: 2023, 1 quarter (PROCUREMENTPLAN/VIEW/62526). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/62526)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-02-03.  
  **Happened** 2023-02-10, 7 days later: LR Pilsonības un migrācijas lietu pārvalde IeM, Attālinātās tiešsaistes iestāšanās rindā funkcionalitātes nodrošināšana un tehniskais atbalsts, izmantojot mobilo aplikāciju (iOS, Android) vienam gadam. [eis:95784](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/95784)
- **Saw** 2024-01-11: "Rīgas nami", SIA, Kinoteātra repertuāra plānošanas un pārdošanas programmatūras uzturēšana | CPV 72200000-7 Programmatūras izstrādes un konsultāciju pakalpoj | planned: 2024, November (PROCUREMENTPLAN/VIEW/72758). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/72758)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-10.  
  **Happened** 2024-10-28, 291 days later: ''Rīgas nami'', SIA, Kinoteātra repertuāra plānošanas un pārdošanas programmatūras ieviešana un uzturēšana. [eis:134447](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/134447)
- **Saw** 2024-03-14: Valsts aizsardzības loģistikas un iepirkumu centrs, Digitālās drukas iekārta SRA3 formāts | CPV 30232110-8 Lāzerprinteri | planned: 2024, 3 quarters (PROCUREMENTPLAN/VIEW/77712). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/77712)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-14.  
  **Happened** 2024-09-23, 193 days later: Valsts aizsardzības loģistikas un iepirkumu centrs, Digitālās drukas iekārtas SRA3 formāts iegāde. [eis:122979](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/122979)
- **Saw** 2025-03-15: Jelgavas valstspilsētas pašvaldība, ABB SCADA sistēmas uzturēšanas pakalpojumi Jelgavas valstspilsētā | CPV 72222300-0 Informācijas tehnoloģijas pakalpojumi | planned: 2025, 2 quarters (PROCUREMENTPLAN/VIEW/90241). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/90241)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-03-15.  
  **Happened** 2025-06-04, 81 days later: Jelgavas valstspilsētas pašvaldība, ABB SCADA sistēmas uzturēšanas pakalpojumi Jelgavas valstspilsētā. [eis:148251](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/148251)
- **Saw** 2025-11-07: Jelgavas valstspilsētas pašvaldība, Drukas iekārtu kasetņu un toneru piegāde, atjaunošana un uzpildīšana | CPV 30125000-1 Fotokopētāju detaļas un piederumi, 30125100-2 Ton | planned: 2025, 4 quarters (PROCUREMENTPLAN/VIEW/94090). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/94090)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-11-07.  
  **Happened** 2025-12-04, 27 days later: Jelgavas valstspilsētas pašvaldība, Drukas iekārtu kasetņu un toneru piegāde, atjaunošana un uzpildīšana. [eis:160347](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/160347)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/59970); 2024-01-09 Valsts meža dienests (PROCUREMENTPLAN/VIEW/72382); 2024-12-21 "Valsts nekustamie īpašumi" VAS (PROCUREMENTPLAN/VIEW/83038).
Tenders with no signal (misses): [ted:825712-2026](https://ted.europa.eu/en/notice/-/detail/825712-2026) 2026-11-27; [eis:182111](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/182111) 2026-11-27; [eis:185773](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/185773) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
