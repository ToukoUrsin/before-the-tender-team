# PROVEN: Latvia: EIS procurement plan lines for design and engineering services (CPV 71), matched by buyer + CPV + title words

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3928 in the file, 2768 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 1067 of 2768 (95% interval 37% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.9% (organisation level; after the signal: 39%; n=2764) |
| Baseline 2: matched organisations without the signal | 0.8% (93 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 3.87 (95% interval 3.43 to 4.37) |
| Lift over matched organisations | 50.12 (95% interval 32.74 to 76.71) |
| Lead time (signal to tender) | median 55.0 days; middle half 16.5 to 124.0; 64% at least 30 days ahead (n=1067) |
| Real tenders in scope | 8503; caught 2460 (29%); missed 6043 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3708 | 32% (1168) | 23% (1935 of 8503) | 4.64 |
| balanced | 365 | 2768 | 39% (1067) | 29% (2460 of 8503) | 3.87 |
| wide | 540 | 2666 | 41% (1081) | 31% (2616 of 8503) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2768 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 37% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.87 (95% interval 3.43 to 4.37) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 50.12 (95% interval 32.74 to 76.71) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3928 of 3928 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 55.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-21: before 39% (768 of 1964), after 37% (299 of 804)

## Leakage
- Signals with any linked tender: 1546. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 161 (15%). Signals dated by an archive copy or an estimate: 3928. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-21: before 39% (768 of 1964), after 37% (299 of 804). Holds.

## Organisations
- 226 organisations in the signals, 225 found as buyers in the corpus (225 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-23: Jelgavas valstspilsētas pašvaldība, Būvniecības ieceres „Celtnieku ielas seguma atjaunošana posmā no Traktoristu ielas līdz Satiksmes ielai, Jelgavā” realizācijas būvuzraudzība | CPV 71247000-1 Būvdarbu uzraudzība | planned: 2023, 2 quarters (PROCUREMENTPLAN/VIEW/65178). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/65178)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-22.  
  **Happened** 2023-05-17, 55 days later: Jelgavas valstspilsētas pašvaldība, Būvniecības ieceres “Celtnieku ielas seguma atjaunošana posmā no Traktoristu ielas līdz Satiksmes ielai, Jelgavā” realizācijas būvuzraudzība. [eis:100733](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/100733)
- **Saw** 2024-03-08: Ropažu novada pašvaldība, Ropažu novada teritorijas plānojuma izstrāde | CPV 71410000-5 Pilsētplānošanas pakalpojumi | planned: 2024, June (PROCUREMENTPLAN/VIEW/77453). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/77453)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-03-08.  
  **Happened** 2024-07-10, 124 days later: Ropažu novada pašvaldība, Ropažu novada teritorijas plānojuma izstrāde. [eis:127513](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/127513)
- **Saw** 2025-04-12: Preiļu novada pašvaldība, Būvuzraudzības pakalpojumi pašvaldības nozīmes koplietošanas ūdensnoteku atjaunošanai Preiļu novadā | CPV 71247000-1 Būvdarbu uzraudzība | planned: 2025, 2 quarters (PROCUREMENTPLAN/VIEW/91594). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/91594)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-04-12.  
  **Happened** 2025-04-28, 16 days later: Preiļu novada pašvaldība, Būvuzraudzības pakalpojumi objektam „Pašvaldības nozīmes koplietošanas ūdensnoteku atjaunošana Preiļu novadā''. [eis:146576](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/146576)
- **Saw** 2025-09-18: Aizkraukles novada pašvaldība, Mērniecības pakalpojumi Neretas apvienības teritorijā | CPV 71355000-1 Uzmērīšanas pakalpojumi | planned: 2025, 3 quarters (PROCUREMENTPLAN/VIEW/93599). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/93599)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-09-18.  
  **Happened** 2025-09-22, 4 days later: Aizkraukles novada pašvaldība, Mērniecības pakalpojumi Neretas apvienības teritorijā. [eis:156538](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/156538)
- **Saw** 2025-10-20: Mārupes novada pašvaldība, Būvniecības ieceres dokumentācijas izstrāde Jaunmārupes sporta centra un Jaunmārupes pamatskolas jumta klaja, koka apakškonstrukciju nomaiņai, siltumizolācijas atjaunošanai un siltināšanai | CPV 71000000-8 Arhitektūras, būvniecības, inženiertehniskie un p | planned: 2025, 4 quarters (PROCUREMENTPLAN/VIEW/93910). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/93910)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-10-20.  
  **Happened** 2026-06-11, 234 days later: Mārupes novada pašvaldība, Būvniecības ieceres dokumentācijas izstrāde Jaunmārupes sporta centra un Jaunmārupes pamatskolas jumta klaja, koka apakškonstrukciju nomaiņai, siltumizolācijas atjaunošanai un siltināšanai. [eis:175171](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/175171)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/60030); 2023-12-29 "Valsts nekustamie īpašumi" VAS (PROCUREMENTPLAN/VIEW/71977); 2025-01-03 "Ceļu satiksmes drošības direkcija" VAS (PROCUREMENTPLAN/VIEW/83532).
Tenders with no signal (misses): [ted:825176-2026](https://ted.europa.eu/en/notice/-/detail/825176-2026) 2026-11-27; [ted:826849-2026](https://ted.europa.eu/en/notice/-/detail/826849-2026) 2026-11-27; [ted:827870-2026](https://ted.europa.eu/en/notice/-/detail/827870-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
