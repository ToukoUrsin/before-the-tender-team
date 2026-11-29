# PROVEN: Latvia: EIS procurement plan lines for construction works (CPV 45), matched by buyer + CPV + title words

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6594 in the file, 4436 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 1879 of 4436 (95% interval 41% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 42%; n=4412) |
| Baseline 2: matched organisations without the signal | 0.5% (113 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 3.24 (95% interval 2.98 to 3.53) |
| Lift over matched organisations | 76.09 (95% interval 51.27 to 112.93) |
| Lead time (signal to tender) | median 48.0 days; middle half 15.0 to 112.0; 62% at least 30 days ahead (n=1879) |
| Real tenders in scope | 12669; caught 4312 (34%); missed 8357 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6269 | 35% (2169) | 27% (3442 of 12669) | 4.18 |
| balanced | 365 | 4436 | 42% (1879) | 34% (4312 of 12669) | 3.24 |
| wide | 540 | 4277 | 44% (1888) | 37% (4671 of 12669) | 2.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4436 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 41% to 44% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.24 (95% interval 2.98 to 3.53) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 76.09 (95% interval 51.27 to 112.93) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 6594 of 6594 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 42% (1292 of 3109), after 44% (587 of 1327)

## Leakage
- Signals with any linked tender: 2835. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 291 (16%). Signals dated by an archive copy or an estimate: 6594. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-07: before 42% (1292 of 3109), after 44% (587 of 1327). Holds.

## Organisations
- 286 organisations in the signals, 284 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-15: Jelgavas novada pašvaldība, Lietus kanalizācijas tīkla izbūve Parka aleja 1, Eleja, Elejas pagasts, Jelgavas novads | CPV 45232400-6 Kanalizācijas ierīkošanas būvdarbi, 45233222-1 Ie | planned: 2023, November (PROCUREMENTPLAN/VIEW/70162). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/70162)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-10-14.  
  **Happened** 2023-10-19, 4 days later: Jelgavas novada pašvaldība, Lietus kanalizācijas tīkla izbūve Parka aleja 1, Eleja, Elejas pagasts, Jelgavas novads. [eis:110230](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/110230)
- **Saw** 2024-02-15: Valmieras novada pašvaldība, Dzelzceļa pievadceļa būvniecība Valmieras Industriālajam parkam | CPV 45234100-7 Dzelzceļa būvdarbi | planned: 2024, 1 quarter (PROCUREMENTPLAN/VIEW/75534). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/75534)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-02-14.  
  **Happened** 2024-03-01, 15 days later: Valmieras novada pašvaldība, Dzelzceļa pievadceļa būvniecība Valmieras Industriālajam parkam. [ted:127942-2024](https://ted.europa.eu/en/notice/-/detail/127942-2024)
- **Saw** 2024-04-05: Liepājas valstspilsētas pašvaldība, Ugunsgrēka atklāšanas un trauksmes signalizācijas sistēmas nomaiņa, Sociālā dzīvojamā mājā, Ģenerālā Baloža iela 1, Liepājā | CPV 45312100-8 Ugunsgrēka signalizācijas sistēmas ierīkošana | planned: 2024, 2 quarters (PROCUREMENTPLAN/VIEW/79465). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/79465)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-04-05.  
  **Happened** 2024-07-26, 112 days later: Liepājas valstspilsētas pašvaldība, Par tiesībām veikt būvdarbus objektā ''Automātiskās ugunsgrēka atklāšanas un trauksmes signalizācijas sistēmas ierīkošana Ģenerāļa Baloža ielā 1, Liepājā''. [eis:127996](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/127996)
- **Saw** 2024-10-09: Valsts aizsardzības militāro objektu un iepirkumu centrs, "Ēkas (023) telpu remontdarbi Atmodas bulvārī 9, Liepājā" | CPV 45000000-7 Celtniecības darbi. | planned: 2024, 4 quarters (PROCUREMENTPLAN/VIEW/82037). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/82037)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-10-09.  
  **Happened** 2024-11-26, 48 days later: Valsts aizsardzības militāro objektu un iepirkumu centrs, ''Ēkas (023) telpu remontdarbi Atmodas bulvārī 9, Liepājā''. [eis:133061](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/133061)
- **Saw** 2025-01-07: Rīgas Stradiņa universitāte, Apvienota projektēšana un būvdarbi RSU dienesta viesnīcas ēkas vides pieejamības pasākumu realizācija Hipokrāta ielā 3, Rīgā | CPV 45000000-7 Celtniecības darbi., 71220000-6 Arhitektūras proj | planned: 2025, 2 quarters (PROCUREMENTPLAN/VIEW/83875). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/83875)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-08-14, 219 days later: Rīgas Stradiņa universitāte, Apvienota projektēšana un būvdarbi RSU dienesta viesnīcas ēkas vides pieejamības pasākumu realizācija Hipokrāta ielā 3, Rīgā. [eis:154067](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/154067)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/60020); 2023-11-15 "Lielais Dzintars" Sabiedrība ar ierobežotu atbildību (PROCUREMENTPLAN/VIEW/71055); 2024-10-27 Jelgavas valstspilsētas pašvaldība (PROCUREMENTPLAN/VIEW/82242).
Tenders with no signal (misses): [ted:825712-2026](https://ted.europa.eu/en/notice/-/detail/825712-2026) 2026-11-27; [ted:826849-2026](https://ted.europa.eu/en/notice/-/detail/826849-2026) 2026-11-27; [eis:186522](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/186522) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
