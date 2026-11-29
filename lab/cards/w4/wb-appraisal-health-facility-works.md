# PARTIAL: World Bank: health project approved, then the first hospital, clinic or laboratory works tender

**Idea.** A health project approved by the board builds or renovates health facilities; the works tender quotes the project ID.
**Rule.** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 7.8% to 18% (lower end must reach 10%))

| | |
|---|---|
| Signals | 149 in the file, 148 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 18 of 148 (95% interval 7.8% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 51%; n=94) |
| Baseline 2: matched organisations without the signal | 31% (13 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.62 (95% interval 1.13 to 2.31) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.50 (95% interval 0.48 to 4.65) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 34 codes ever seen in a notice |
| Lead time (signal to tender) | median 811.0 days; middle half 644.2 to 974.8; 100% at least 30 days ahead (n=18) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first health facility works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 149 | 4.7% (7) | n/a (0 of 0) | 1.06 |
| balanced | 1095 | 148 | 12% (18) | n/a (0 of 0) | 1.62 |
| wide | 1460 | 129 | 16% (20) | n/a (0 of 0) | 2.28 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 148 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 7.8% to 18% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 34 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.62 (95% interval 1.13 to 2.31) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 811.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-06-29: before 9.7% (10 of 103), after 18% (8 of 45)

## Leakage
- Signals with any linked tender: 34. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 34; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-06-29: before 9.7% (10 of 103), after 18% (8 of 45). Holds.

## Organisations
- 149 organisations in the signals, 94 found as buyers in the corpus (34 exact name, 0 by name inside name, 60 by key words, 0 by national id); 55 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-05-19: World Bank project P157291 (Cambodia), Project appraisal document: Cambodia - Health Equity and Quality Improvement Project (P157291). [source](http://documents.worldbank.org/curated/en/344131468193769008)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days. Window closes 2019-05-19.  
  **Happened** 2019-01-18, 974 days later: World Bank project P157291 (Cambodia), Construction of 15 EmONC facilities (Maternity and Neonatal) in Chamkar Lue RH-Kampong Cham, Baray Santuk RH-Kampong Thom and Snuol RH-Kratie.. [OP00064691](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00064691)
- **Saw** 2020-04-03: World Bank project P173750 (Ethiopia), Project appraisal document: Ethiopia - COVID-19 Emergency Response Project (P173750). [source](http://documents.worldbank.org/curated/en/933841586193140802)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days. Window closes 2023-04-03.  
  **Happened** 2021-02-12, 315 days later: World Bank project P173750 (Ethiopia), Blacklion Hospital COVID 19 dedicated building renovation works. [OP00116810](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00116810)
- **Saw** 2020-04-26: World Bank project P173872 (El Salvador), Project appraisal document: El Salvador - COVID-19 Emergency Response Project (P173872). [source](http://documents.worldbank.org/curated/en/908181587944508543)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days. Window closes 2023-04-26.  
  **Happened** 2022-05-26, 760 days later: World Bank project P173872 (El Salvador), Adecuación de infraestructura para la sustitución del sistema de generación de vapor Hospital Nueva Concepción, Chalatenango. [OP00181553](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00181553)
- **Saw** 2022-02-24: World Bank project P177987 (Belize), Project appraisal document: Belize - COVID-19 Project (P177987). [source](http://documents.worldbank.org/curated/en/252601645730521531)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days. Window closes 2025-02-23.  
  **Happened** 2024-12-17, 1027 days later: World Bank project P177987 (Belize), Construction of Autoclave Houses at the Punta Gorda and Corozal Community Hospitals. [OP00329253](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00329253)
- **Saw** 2023-10-24: World Bank project P178831 (Tajikistan), Project appraisal document: Tajikistan - Millati Solim Project (P178831). [source](http://documents.worldbank.org/curated/en/099100423165034155)  
  **Predicted** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days. Window closes 2026-10-23.  
  **Happened** 2025-07-29, 644 days later: World Bank project P178831 (Tajikistan), Repair of medical facilities: Dangara RHCs: Lot 1 B.Poyon & Chorsada; Lot 2 Gargara & Safobakhsh; SESs: Lot 3, 1 in Shahritus, 1 in N.Khusrav districts; Lot 4 1 in Temurmalik and 1in Hamadoni district; Lot 5 1 in Panj districts; Lot 6 1 in Lakhsh district. [OP00370962](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00370962)

Signals with no tender (false alarms): 2022-07-29 World Bank project P178587 (Lebanon) (P178587); 2021-04-05 World Bank project P120435 (Kyrgyz Republic) (P120435); 2019-09-02 World Bank project P168539 (OECS Countries) (P168539).

Corpus: 4,720,359 notices (2,120,847 calls), 2014-03-10 to 2026-11-27; plus lab/corpus_extra/w4df-wb-health-works-notices.jsonl (569 tenders). Thresholds: lab/bench.py, top of file.
