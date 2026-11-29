# PROVEN: World Bank: health project enters the pipeline, then the first medical or laboratory goods tender

**Idea.** A planned health project becomes public years before it buys medical and laboratory equipment.
**Rule.** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API (v3)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 174 in the file, 174 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 42 of 174 (95% interval 18% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 59%; n=153) |
| Baseline 2: matched organisations without the signal | 31% (113 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.88 (95% interval 1.44 to 2.46) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.60 (95% interval 0.95 to 2.70) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 80 codes ever seen in a notice |
| Lead time (signal to tender) | median 787.5 days; middle half 586.8 to 966.0; 100% at least 30 days ahead (n=42) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first medical or laboratory goods tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 174 | 10% (18) | n/a (0 of 0) | 1.20 |
| balanced | 1095 | 174 | 24% (42) | n/a (0 of 0) | 1.88 |
| wide | 1460 | 166 | 33% (54) | n/a (0 of 0) | 2.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 174 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 18% to 31% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 80 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.88 (95% interval 1.44 to 2.46) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 787.5 days (need 30)
- PASS **holds after the cut date**: cut 2020-12-10: before 23% (28 of 123), after 27% (14 of 51)

## Leakage
- Signals with any linked tender: 80. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 80; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2020-12-10: before 23% (28 of 123), after 27% (14 of 51). Holds.

## Organisations
- 174 organisations in the signals, 153 found as buyers in the corpus (80 exact name, 0 by name inside name, 73 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-11-23: World Bank project P156012 (Burundi), First project information document: Concept Project Information Document-Integrated Safeguards Document - Health System Support Project ("KIRA") - P156012 (P156012). [source](http://documents.worldbank.org/curated/en/913561479912289581)  
  **Predicted** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2019-11-23.  
  **Happened** 2018-06-28, 582 days later: World Bank project P156012 (Burundi), Acquisition des équipements pour les écoles paramédicales ( Unités d' investissement). [OP00054948](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00054948)
- **Saw** 2020-03-10: World Bank project P163476 (Lebanon), First project information document: Restructuring Integrated Safeguards Data Sheet - Lebanon Health Resilience Project - P163476 (P163476). [source](http://documents.worldbank.org/curated/en/668731583868959020)  
  **Predicted** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2023-03-10.  
  **Happened** 2021-02-24, 351 days later: World Bank project P163476 (Lebanon), Procurement of Pfizer Vaccine Related Accessories. [OP00118479](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00118479)
- **Saw** 2020-04-03: World Bank project P173845 (Burundi), First project information document: Project Information Document - Burundi COVID19 Preparedness and Response Project - P173845 (P173845). [source](http://documents.worldbank.org/curated/en/581521585906986734)  
  **Predicted** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2023-04-03.  
  **Happened** 2022-11-10, 951 days later: World Bank project P173845 (Burundi), Achat des médicaments pour les centres/unités de prise en charge des cas de COVID-19. [OP00205186](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00205186)
- **Saw** 2020-04-22: World Bank project P173933 (Solomon Islands), First project information document: Project Information Document - Solomon Islands COVID-19 Emergency Response Project - P173933 (P173933). [source](http://documents.worldbank.org/curated/en/794571587594600052)  
  **Predicted** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2023-04-22.  
  **Happened** 2023-02-08, 1022 days later: World Bank project P173933 (Solomon Islands), Vehicles to support vaccine deployment. [OP00213922](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00213922)
- **Saw** 2022-12-06: World Bank project P179550 (Cote d'Ivoire), First project information document: Concept Project Information Document (PID) - Cote d'Ivoire Health, Nutrition, and Early Childhood Development Program for UHC - P179550 (P179550). [source](http://documents.worldbank.org/curated/en/099440212062217458)  
  **Predicted** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days. Window closes 2025-12-05.  
  **Happened** 2025-01-22, 778 days later: World Bank project P179550 (Cote d'Ivoire), Acquisition de vaccins de routine et de médicaments pour l'INHP. [OP00334958](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00334958)

Signals with no tender (false alarms): 2020-02-12 World Bank project P172031 (Somalia) (P172031); 2020-10-21 World Bank project P167890 (Congo, Republic of) (P167890); 2017-06-14 World Bank project P163532 (Kosovo) (P163532).

Corpus: 4,720,359 notices (2,120,847 calls), 2013-08-08 to 2026-11-26; plus lab/corpus_extra/w4df-wb-medlab-goods-notices.jsonl (1731 tenders). Thresholds: lab/bench.py, top of file.
