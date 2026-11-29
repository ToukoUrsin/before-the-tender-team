# PROVEN: World Bank: general procurement notice, then the first tender (projects with no earlier tender)

**Idea.** A project announces in one general notice that it will buy works and goods; the first invitation for bids quoting the project number follows within months.
**Rule.** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank procurement notices API

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1596 in the file, 1446 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 536 of 1446 (95% interval 35% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 54%; n=1158) |
| Baseline 2: matched organisations without the signal | 18% (1883 control organisations) |
| Same organisations, same length of time just before the signal | 7.8% |
| Lift over random days | 3.31 (95% interval 2.88 to 3.81) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.94 (95% interval 2.56 to 3.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 1073 codes ever seen in a notice |
| Lead time (signal to tender) | median 172.5 days; middle half 87.8 to 254.2; 91% at least 30 days ahead (n=536) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the first tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1526 | 20% (306) | n/a (0 of 0) | 2.41 |
| balanced | 365 | 1446 | 37% (536) | n/a (0 of 0) | 3.31 |
| wide | 730 | 1295 | 54% (702) | n/a (0 of 0) | 4.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1446 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 35% to 40% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1073 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.31 (95% interval 2.88 to 3.81) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 172.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-08-23: before 34% (342 of 1012), after 45% (194 of 434)

## Leakage
- Signals with any linked tender: 1073. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 14 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1073; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-08-23: before 34% (342 of 1012), after 45% (194 of 434). Holds.

## Organisations
- 1596 organisations in the signals, 1239 found as buyers in the corpus (1073 exact name, 0 by name inside name, 166 by key words, 0 by national id); 357 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-11-05: World Bank project P160427 (Eastern and Southern Africa), General procurement notice: Temane Regional Electricity Project (P160427). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00075551)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2020-11-04.  
  **Happened** 2020-01-31, 87 days later: World Bank project P160427 (Eastern and Southern Africa), LOT 6 - OVERHEAD TRANSMISSION LINE PACKAGE (CHIBUTO SS TO MAPUTO SS). [OP00083802](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00083802)
- **Saw** 2021-11-29: World Bank project P170391 (Guatemala), General procurement notice: Guatemala Dedicated Grant Mechanism for Indigenous Peoples and Local Communities Project (P170391). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00156324)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2022-11-29.  
  **Happened** 2022-08-10, 254 days later: World Bank project P170391 (Guatemala), Adquisición de pilones de plantas medicinales y frutales (Iniciativas de seguridad alimentaria).. [OP00190836](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00190836)
- **Saw** 2022-03-29: World Bank project P169168 (Tajikistan), General procurement notice: Early Childhood Development to Build Tajikistan’s Human Capital Project (P169168). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00172624)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2023-03-29.  
  **Happened** 2023-02-06, 314 days later: World Bank project P169168 (Tajikistan), Purchase and distribution of basic equipment for PHCs. [OP00210516](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00210516)
- **Saw** 2025-06-04: World Bank project P500565 (Kazakhstan), General procurement notice: Transport Resilience and Connectivity Enhancement Project (Jezkazgan-Karagandy Section of TCITR (Mid (P500565). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00296739)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2026-06-04.  
  **Happened** 2025-07-09, 35 days later: World Bank project P500565 (Kazakhstan), The project provides for reconstruction of 4 sections of Jezqazgan - Karagandy corridor using an integrated design, build, and maintain approach under Output and Performance-based road contract
(OPBRC) arrangement.. [OP00367381](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00367381)
- **Saw** 2025-06-12: World Bank project P179698 (Kenya), General procurement notice: Building Resilient and Responsive Health Systems (P179698). [source](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00363567)  
  **Predicted** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days. Window closes 2026-06-12.  
  **Happened** 2025-12-01, 172 days later: World Bank project P179698 (Kenya), Supply and Delivery of Pharmaceutical Products -Solid Dosage Forms in 7 No. Lots. [OP00411150](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00411150)

Signals with no tender (false alarms): 2025-11-24 World Bank project P170848 (Dominican Republic) (P170848); 2021-10-27 World Bank project P170236 (Cabo Verde) (P170236); 2018-05-01 World Bank project P162737 (Solomon Islands) (P162737).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.
