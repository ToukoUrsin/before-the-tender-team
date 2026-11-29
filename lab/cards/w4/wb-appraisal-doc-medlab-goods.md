# PARTIAL: World Bank: any project approved, then the first medical or laboratory goods tender

**Idea.** Projects in every sector buy medical and laboratory equipment (agriculture and education laboratories, veterinary services, food safety), and the tender quotes the project ID.
**Rule.** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PARTIAL.** fails: hit rate (8.6%, 95% interval 7.3% to 10% (lower end must reach 10%))

| | |
|---|---|
| Signals | 2074 in the file, 1670 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.6%: 143 of 1670 (95% interval 7.3% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 45% (organisation level; after the signal: 69%; n=1426) |
| Baseline 2: matched organisations without the signal | 49% (22 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.54 (95% interval 1.44 to 1.65) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.28 (95% interval 0.89 to 1.84) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 315 codes ever seen in a notice |
| Lead time (signal to tender) | median 665.0 days; middle half 401.5 to 906.0; 99% at least 30 days ahead (n=143) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first medical or laboratory goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 1860 | 5.1% (94) | n/a (0 of 0) | 1.36 |
| balanced | 1095 | 1670 | 8.6% (143) | n/a (0 of 0) | 1.54 |
| wide | 1460 | 1472 | 11% (169) | n/a (0 of 0) | 1.72 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1670 scoreable signals (need 30)
- FAIL **hit rate**: 8.6%, 95% interval 7.3% to 10% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 315 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.54 (95% interval 1.44 to 1.65) over a baseline of 45%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 665.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-06-25: before 7.5% (88 of 1172), after 11% (55 of 498)

## Leakage
- Signals with any linked tender: 315. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 315; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-06-25: before 7.5% (88 of 1172), after 11% (55 of 498). Holds.

## Organisations
- 2074 organisations in the signals, 1758 found as buyers in the corpus (314 exact name, 0 by name inside name, 1444 by key words, 0 by national id); 316 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-09-21: World Bank project P164536 (Madagascar), Project appraisal document: Madagascar - Integrated Growth Poles and Corridor SOP 2 Project (P164536). [source](http://documents.worldbank.org/curated/en/348081537500634040)  
  **Predicted** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2021-09-20.  
  **Happened** 2021-06-22, 1005 days later: World Bank project P164536 (Madagascar), MRI - Fourniture et livraison de matériels de prise de vue et accessoires en appui au service de  communication du MTTM. [OP00134592](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00134592)
- **Saw** 2020-09-11: World Bank project P161305 (Kenya), Project appraisal document: Kenya - Horn of Africa Gateway Development Project (P161305). [source](http://documents.worldbank.org/curated/en/607871599876158923)  
  **Predicted** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2023-09-11.  
  **Happened** 2021-10-12, 396 days later: World Bank project P161305 (Kenya), MTRD:  Design, Supply, Installation and Commissioning of Integrated Information System: Lot 1: Client Server System (CSS); Lot 2: Library Information Management System (LIMS); Lot 3:Laboratory Management System (LMS);Lot 4: Pavement Management System(PMS). [OP00150055](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00150055)
- **Saw** 2021-06-28: World Bank project P174177 (Peru), Project appraisal document: Peru - Strengthening of the Public Health Emergency Preparedness and Response Project (P174177). [source](http://documents.worldbank.org/curated/en/338981624845778878)  
  **Predicted** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2024-06-27.  
  **Happened** 2023-04-24, 665 days later: World Bank project P174177 (Peru), ADQUISICIÓN DE EQUIPOS PARA PCR PARA LABORATORIO DE BIOLOGÍA MOLECULAR DE LOS LABORATORIOS REFERENCIALES REGIONALES DE SALUD PÚBLICA. [OP00224592](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00224592)
- **Saw** 2021-08-02: World Bank project P176630 (Angola), Project appraisal document: Angola - COVID-19 Strategic Preparedness and Response Project (P176630). [source](http://documents.worldbank.org/curated/en/825051627869639144)  
  **Predicted** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2024-08-01.  
  **Happened** 2022-06-03, 305 days later: World Bank project P176630 (Angola), Procurement of Test Kits, Reagents and Laboratorial Consumables. [OP00182479](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00182479)
- **Saw** 2023-10-24: World Bank project P178831 (Tajikistan), Project appraisal document: Tajikistan - Millati Solim Project (P178831). [source](http://documents.worldbank.org/curated/en/099100423165034155)  
  **Predicted** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2026-10-23.  
  **Happened** 2026-04-16, 905 days later: World Bank project P178831 (Tajikistan), Furniture, equipment & sanitary items for 14 RHCs in Dangara, Temurmalik, Levakant, Nurek city & Baljuvon & 1 DHC in Temurmalik: 
Lot 1: Office furniture 
Lot 2: Medical equiment and furniture 
Lot 3: Office equipment 
Lot 4: Sanitary items. [OP00438492](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00438492)

Signals with no tender (false alarms): 2021-08-02 World Bank project P176013 (Lebanon) (P176013); 2021-04-05 World Bank project P123457 (Bangladesh) (P123457); 2018-11-03 World Bank project P164603 (Ghana) (P164603).

Corpus: 4,720,359 notices (2,120,847 calls), 2013-08-08 to 2026-11-26; plus lab/corpus_extra/w4df-wb-medlab-goods-notices.jsonl (1731 tenders). Thresholds: lab/bench.py, top of file.
