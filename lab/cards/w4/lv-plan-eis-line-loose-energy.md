# PROVEN: Latvia: EIS procurement plan lines for energy (CPV 09, 31 and 65), matched by buyer + CPV + title words

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1981 in the file, 1450 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 773 of 1450 (95% interval 51% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 53%; n=1447) |
| Baseline 2: matched organisations without the signal | 3.1% (97 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.60 (95% interval 1.47 to 1.75) |
| Lift over matched organisations | 17.00 (95% interval 12.72 to 22.72) |
| Lead time (signal to tender) | median 96.0 days; middle half 32.0 to 197.0; 76% at least 30 days ahead (n=773) |
| Real tenders in scope | 4635; caught 1501 (32%); missed 3134 |
| Of those in Viran's dataset | 17 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1885 | 38% (717) | 23% (1062 of 4635) | 2.04 |
| balanced | 365 | 1450 | 53% (773) | 32% (1501 of 4635) | 1.60 |
| wide | 540 | 1398 | 57% (803) | 35% (1639 of 4635) | 1.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1450 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 51% to 56% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.60 (95% interval 1.47 to 1.75) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.00 (95% interval 12.72 to 22.72) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1981 of 1981 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 96.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-03: before 54% (553 of 1022), after 51% (220 of 428)

## Leakage
- Signals with any linked tender: 1109. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 64 (8.3%). Signals dated by an archive copy or an estimate: 1981. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-03: before 54% (553 of 1022), after 51% (220 of 428). Holds.

## Organisations
- 317 organisations in the signals, 316 found as buyers in the corpus (315 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-28: Rīgas Tehniskā universitāte, Elektronikas komponentes | CPV 31711100-4 Elektroniskie komponenti | planned: 2023, 1 quarter (PROCUREMENTPLAN/VIEW/63895). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/63895)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-02-28.  
  **Happened** 2023-03-10, 10 days later: Rīgas Tehniskā universitāte, Elektronikas komponentes. [eis:97523](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/97523)
- **Saw** 2023-04-01: Pašvaldības aģentūra "Višķi", Degvielas iegāde | CPV 09100000-0 Degvielas | planned: 2023, December (PROCUREMENTPLAN/VIEW/66207). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/66207)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-03-31.  
  **Happened** 2023-12-22, 265 days later: Pašvaldības aģentūra 'Višķi', Degvielas iegāde pašvaldības aģentūrai “Višķi”. [eis:114322](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/114322)
- **Saw** 2023-04-27: RD iestāde: RĪGAS PILSĒTAS ATTĪSTĪBAS DEPARTAMENTS. RD iestādes kods: 207, Globālās pozicionēšanas satelītu sistēmas bāzes staciju uztvērēju ar programmatūru un antenu piegāde | CPV 31000000-6 Elektriskie mehānismi, aparāti, iekārtas un palīg | planned: 2023, 2 quarters (PROCUREMENTPLAN/VIEW/67278). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/67278)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-04-26.  
  **Happened** 2023-08-01, 96 days later: RD iestāde: RĪGAS PILSĒTAS ATTĪSTĪBAS DEPARTAMENTS. RD iestādes kods: 207, Globālās pozicionēšanas satelītu sistēmas bāzes staciju uztvērēju ar programmatūru un antenu piegāde. [eis:106144](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/106144)
- **Saw** 2024-11-13: "Gaso" AS, Dabasgāzes iegāde akciju sabiedrības “Gaso” vajadzībām | CPV 09123000-7 Dabasgāze | planned: 2024, 4 quarters (PROCUREMENTPLAN/VIEW/82390). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/82390)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-11-13.  
  **Happened** 2024-12-15, 32 days later: ''Gaso'' AS, Par dabasgāzes iegādi akciju sabiedrības ''Gaso'' vajadzībām. [eis:134407](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/134407)
- **Saw** 2025-02-20: Paula Stradiņa klīniskā universitātes slimnīca, Degvielas iegāde slimnīcas autotransporta vajadzībām | CPV 09100000-0 Degvielas | planned: 2025, 1 quarter (PROCUREMENTPLAN/VIEW/87351). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/87351)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2026-02-20.  
  **Happened** 2025-09-05, 197 days later: Paula Stradiņa klīniskā universitātes slimnīca, Degvielas iegāde slimnīcas autotransporta vajadzībām. [eis:155684](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/155684)

Signals with no tender (false alarms): 2023-01-03 Veselības inspekcija (PROCUREMENTPLAN/VIEW/59984); 2023-08-20 Traumatoloģijas un ortopēdijas slimnīca, VSIA (PROCUREMENTPLAN/VIEW/69480); 2024-11-06 Ogres rajona slimnīca, SIA (PROCUREMENTPLAN/VIEW/82314).
Tenders with no signal (misses): [ted:823362-2026](https://ted.europa.eu/en/notice/-/detail/823362-2026) 2026-11-26; [ted:823913-2026](https://ted.europa.eu/en/notice/-/detail/823913-2026) 2026-11-26; [eis:183870](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/183870) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
