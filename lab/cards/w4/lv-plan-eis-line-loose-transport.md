# PROVEN: Latvia: EIS procurement plan lines for transport (CPV 34 and 60), matched by buyer + CPV + title words

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1605 in the file, 1200 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 581 of 1200 (95% interval 46% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 48%; n=1199) |
| Baseline 2: matched organisations without the signal | 1.3% (77 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 2.59 (95% interval 2.27 to 2.96) |
| Lift over matched organisations | 35.67 (95% interval 21.95 to 57.98) |
| Lead time (signal to tender) | median 64.0 days; middle half 20.0 to 167.0; 67% at least 30 days ahead (n=581) |
| Real tenders in scope | 3959; caught 1305 (33%); missed 2654 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1505 | 37% (550) | 25% (974 of 3959) | 3.20 |
| balanced | 365 | 1200 | 48% (581) | 33% (1305 of 3959) | 2.59 |
| wide | 540 | 1128 | 51% (580) | 35% (1401 of 3959) | 2.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1200 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 46% to 51% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.59 (95% interval 2.27 to 2.96) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 35.67 (95% interval 21.95 to 57.98) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1605 of 1605 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-08: before 48% (399 of 840), after 51% (182 of 360)

## Leakage
- Signals with any linked tender: 802. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 70 (12%). Signals dated by an archive copy or an estimate: 1605. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-08: before 48% (399 of 840), after 51% (182 of 360). Holds.

## Organisations
- 268 organisations in the signals, 267 found as buyers in the corpus (267 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-29: Siguldas novada pašvaldība, Pasažieru autobusa iegāde Siguldas novada pašvaldībai | CPV 34121000-1 Autobusi un tūristu autobusi | planned: 2023, August (PROCUREMENTPLAN/VIEW/69170). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/69170)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-07-28.  
  **Happened** 2023-08-03, 5 days later: Siguldas novada pašvaldība, Pasažieru autobusa iegāde Siguldas novada pašvaldībai. [eis:105977](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/105977)
- **Saw** 2023-09-22: "Ogres Namsaimnieks" SIA, Jaunas automašīnas iegāde | CPV 34100000-8 Mehāniskie transportlīdzekļi | planned: 2023, September (PROCUREMENTPLAN/VIEW/69863). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/69863)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-09-21.  
  **Happened** 2024-03-07, 167 days later: ''Ogres Namsaimnieks'' SIA, Jaunas automašīnas iegāde. [eis:118945](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/118945)
- **Saw** 2023-12-13: Valmieras novada pašvaldība, Sabiedriskā transporta pakalpojumu sniegšana ar autobusiem Valmieras pilsētā | CPV 60112000-6 Sabiedriskie autotransporta pakalpojumi | planned: 2024, 1 quarter (PROCUREMENTPLAN/VIEW/71462). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/71462)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-12-12.  
  **Happened** 2024-02-15, 64 days later: Valmieras novada pašvaldība, Sabiedriskā transporta pakalpojumu sniegšana ar autobusiem Valmieras pilsētā. [eis:117034](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/117034)
- **Saw** 2023-12-23: Meža pētīšanas stacija, Autotransporta noma pasažieru pārvadāšanai | CPV 60172000-4 Autobusu ar šoferi noma | planned: 2024, 1 quarter (PROCUREMENTPLAN/VIEW/71907). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/71907)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2024-12-22.  
  **Happened** 2024-01-12, 20 days later: Meža pētīšanas stacija, Autotransporta noma neregulārai pasažieru pārvadāšanai. [eis:115178](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/115178)
- **Saw** 2024-01-31: Ādažu novada pašvaldības aģentūra "Carnikavas Komunālserviss", Tehniskās sāls piegāde | CPV 34927100-2 Sāls ceļu kaisīšanai | planned: 2024, 4 quarters (PROCUREMENTPLAN/VIEW/74654). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/74654)  
  **Predicted** If a Latvian buyer publishes a line in its EIS procurement plan, expect a tender from the same buyer with the same CPV (4 digits) and the three most distinctive words of the line's title within 365 days. Window closes 2025-01-30.  
  **Happened** 2024-10-18, 261 days later: Ādažu novada pašvaldības aģentūra ''Carnikavas Komunālserviss'', Tehniskās sāls piegāde Ādažu novadam. [eis:133896](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/133896)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/59998); 2023-12-20 "Rīgas meži", SIA (PROCUREMENTPLAN/VIEW/71626); 2024-12-23 "Rīgas meži", SIA (PROCUREMENTPLAN/VIEW/83146).
Tenders with no signal (misses): [eis:186666](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/186666) 2026-11-27; [eis:186278](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/186278) 2026-11-26; [ted:817901-2026](https://ted.europa.eu/en/notice/-/detail/817901-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
