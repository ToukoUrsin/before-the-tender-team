# PROVEN: Latvia: EIS procurement plan lines, transport (CPV 34, 60)

**Idea.** Latvian buyers must publish a purchase plan in the national e-procurement system; each line is one planned tender, and the tender page later links back to its plan line.
**Rule.** If a Latvian buyer publishes a line for transport (CPV 34, 60) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Latvia EIS procurement plans (Iepirkumu plāni), every published line of plan years 2023 to 2026

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1605 in the file, 1213 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 265 of 1213 (95% interval 20% to 24%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 94%; n=1196) |
| Baseline 2: matched organisations without the signal | 80% (77 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.09 (95% interval 1.06 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 1.14 to 1.22) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 365 codes ever seen in a notice |
| Lead time (signal to tender) | median 52.0 days; middle half 15.0 to 147.0; 65% at least 30 days ahead (n=265) |
| Real tenders in scope | 3959; caught 339 (8.6%); missed 3620 |
| Of those in Viran's dataset | 7 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1518 | 17% (261) | 7.0% (275 of 3959) | 1.15 |
| balanced | 365 | 1213 | 22% (265) | 8.6% (339 of 3959) | 1.09 |
| wide | 540 | 1141 | 22% (254) | 8.8% (350 of 3959) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1213 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 20% to 24% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 358 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.09 (95% interval 1.06 to 1.12) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1605 of 1605 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 21% (175 of 849), after 25% (90 of 364)

## Leakage
- Signals with any linked tender: 358. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 44 (17%). Signals dated by an archive copy or an estimate: 1605. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 365; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 7.

## Out of time
- cut 2025-01-07: before 21% (175 of 849), after 25% (90 of 364). Holds.

## Organisations
- 268 organisations in the signals, 267 found as buyers in the corpus (267 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-28: Jelgavas novada pašvaldība, Par transporta pakalpojumu nodrošināšanu Jelgavas novada pašvaldības iestāžu vajadzībām | CPV 60172000-4 Autobusu ar šoferi noma | planned: 2023, May | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/65759). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/65759)  
  **Predicted** If a Latvian buyer publishes a line for transport (CPV 34, 60) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2024-03-27.  
  **Happened** 2023-05-19, 52 days later: Jelgavas novada pašvaldība, Par transporta pakalpojumu nodrošināšanu Jelgavas novada pašvaldības iestāžu vajadzībām. [eis:101058](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/101058)
- **Saw** 2024-01-20: Valsts ieņēmumu dienests, Transportlīdzekļa iegāde VID vajadzībām | CPV 34110000-1 Vieglie automobiļi | planned: 2024, 3 quarters | Public Procurement Law, Open competition, Terminated (PROCUREMENTPLAN/VIEW/73723). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/73723)  
  **Predicted** If a Latvian buyer publishes a line for transport (CPV 34, 60) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2025-01-19.  
  **Happened** 2024-09-23, 247 days later: Valsts ieņēmumu dienests, Transportlīdzekļa iegāde VID vajadzībām. [eis:121711](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/121711)
- **Saw** 2025-01-21: Latvijas Republikas Saeima, Transportlīdzekļu piegāde | CPV 34100000-8 Mehāniskie transportlīdzekļi | planned: 2025, 2 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/84855). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/84855)  
  **Predicted** If a Latvian buyer publishes a line for transport (CPV 34, 60) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-01-21.  
  **Happened** 2025-06-17, 147 days later: Latvijas Republikas Saeima, Transportlīdzekļu piegāde. [eis:150165](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/150165)
- **Saw** 2025-05-18: Augšdaugavas novada pašvaldības Centrālā pārvalde, Jaunu, aprīkotu autotransporta līdzekļu iegāde Augšdaugavas novada pašvaldības policijas vajadzībām | CPV 34114200-1 Policijas automašīnas | planned: 2025, June | Public Procurement Law, Open competition, Discontinued (PROCUREMENTPLAN/VIEW/92242). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/92242)  
  **Predicted** If a Latvian buyer publishes a line for transport (CPV 34, 60) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-05-18.  
  **Happened** 2025-06-02, 15 days later: Augšdaugavas novada pašvaldības Centrālā pārvalde, Jaunu, aprīkotu autotransporta līdzekļu iegāde Augšdaugavas novada pašvaldības policijas vajadzībām. [eis:148779](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/148779)
- **Saw** 2025-10-16: Aizkraukles novada pašvaldība, Jaunas automašīnas piegāde Aizkraukles novada pašvaldībai | CPV 34144900-7 Elektriskie transportlīdzekļi, 66000000-0 Finanšu | planned: 2025, 4 quarters | Public Procurement Law, Open competition, Contracted (PROCUREMENTPLAN/VIEW/93874). [source](https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/93874)  
  **Predicted** If a Latvian buyer publishes a line for transport (CPV 34, 60) in its EIS procurement plan, expect the EIS tender that links back to that plan line within 365 days. Window closes 2026-10-16.  
  **Happened** 2025-10-19, 3 days later: Aizkraukles novada pašvaldība, Jaunas automašīnas piegāde Aizkraukles novada pašvaldībai. [eis:158444](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/158444)

Signals with no tender (false alarms): 2023-01-03 "Latvijas gaisa satiksme", VAS (PROCUREMENTPLAN/VIEW/59998); 2023-11-30 "Latvijas dzelzceļš" VAS (PROCUREMENTPLAN/VIEW/71281); 2024-12-18 "ZAAO", SIA (PROCUREMENTPLAN/VIEW/82873).
Tenders with no signal (misses): [eis:186666](https://www.eis.gov.lv/EKEIS/Supplier/Procurement/186666) 2026-11-27; [ted:820570-2026](https://ted.europa.eu/en/notice/-/detail/820570-2026) 2026-11-26; [ted:822553-2026](https://ted.europa.eu/en/notice/-/detail/822553-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-11-28; plus lab/corpus_extra/w4pe-lv-eis-tenders.jsonl (67662 tenders). Thresholds: lab/bench.py, top of file.
