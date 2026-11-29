# PROVEN: USA, Georgia: design-team solicitation for a University System of Georgia building (J-number) before the construction solicitation for the same J-number

**Idea.** The Board of Regents first seeks a program manager or design professional for project J-xxx; the construction manager, design-build or bid solicitation for J-xxx follows weeks later.
**Rule.** If the Georgia Procurement Registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Georgia Procurement Registry, program manager and design professional solicitations of the Board of Regents (title or event id carries the J-number)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 136 in the file, 114 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 72%: 82 of 114 (95% interval 63% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=114) |
| Baseline 2: matched organisations without the signal | 20% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.98 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 4.96 (95% interval 3.44 to 7.14) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 110 codes ever seen in a notice |
| Lead time (signal to tender) | median 44.0 days; middle half 29.0 to 72.5; 73% at least 30 days ahead (n=82) |
| Real tenders in scope | 144; caught 94 (65%); missed 50 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: first notice of the project: any design-team notice / (same) / program manager notice only
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 45 | 96% (43) | 35% (50 of 144) | 1.00 |
| balanced | 0.6 | 114 | 72% (82) | 65% (94 of 144) | 1.00 |
| wide | 0.0 | 114 | 72% (82) | 65% (94 of 144) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 114 scoreable signals (need 30)
- PASS **hit rate**: 72%, 95% interval 63% to 79% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 110 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.98 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 44.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-06: before 66% (53 of 80), after 85% (29 of 34)

## Leakage
- Signals with any linked tender: 110. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 110; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-09-06: before 66% (53 of 80), after 85% (29 of 34). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-05-22: Board of Regents of the University System of Georgia, Renovation & Expansion of Biology Building | registry event J-269-PM | PM solicitation (J-269). [source](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1647200J-269-PM&sourceSystemType=doas)  
  **Predicted** If the Georgia Procurement Registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days. Window closes 2016-05-21.  
  **Happened** 2015-09-08, 109 days later: Board of Regents of the University System of Georgia, CM Svcs - Renovation & Expansion Biology Bldg -UWG. [ga-gpr:J-269-CM](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1640900J-269-CM&sourceSystemType=doas)
- **Saw** 2018-05-08: Board of Regents of the University System of Georgia, Convocation Center | registry event J-327-PM | PM solicitation (J-327). [source](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1947200J-327-PM&sourceSystemType=doas)  
  **Predicted** If the Georgia Procurement Registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days. Window closes 2019-05-08.  
  **Happened** 2018-06-19, 42 days later: Board of Regents of the University System of Georgia, CM Svcs -  Gerogia State Univ.- Convocation Center. [ga-gpr:J-327-CM](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1840900J-327-CM&sourceSystemType=doas)
- **Saw** 2021-05-12: Board of Regents of the University System of Georgia, Cumming Academic Building Addition | registry event J-378-PM | PM solicitation (J-378). [source](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2147200J-378-PM&sourceSystemType=doas)  
  **Predicted** If the Georgia Procurement Registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days. Window closes 2022-05-12.  
  **Happened** 2021-07-19, 68 days later: Board of Regents of the University System of Georgia, CM Svcs- Cumming Academic Building Addition, UNG. [ga-gpr:J-378-CM](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2240900J-378-CM&sourceSystemType=doas)
- **Saw** 2023-08-24: Board of Regents of the University System of Georgia, Carter Library Renovation | registry event J-413-DP | DP solicitation (J-413). [source](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2447200J-413-DP&sourceSystemType=doas)  
  **Predicted** If the Georgia Procurement Registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days. Window closes 2024-08-23.  
  **Happened** 2023-09-07, 14 days later: Board of Regents of the University System of Georgia, J-413-CM Georgia Southwestern State University - Carter Library Renovation. [ga-gpr:PE-47200-RFQ-2024-000000002](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2024-000000002&sourceSystemType=gpr20)
- **Saw** 2025-06-12: Board of Regents of the University System of Georgia, CSU J-445-PM, Space Science / Robotics Facility | registry event PE-47200-RFQ-2025-000000091 | PM solicitation (J-445). [source](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2025-000000091&sourceSystemType=gpr20)  
  **Predicted** If the Georgia Procurement Registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days. Window closes 2026-06-12.  
  **Happened** 2025-07-11, 29 days later: Board of Regents of the University System of Georgia, J-445-CM/GC Space Science/Robotics Facility - Columbus State University. [ga-gpr:PE-40900-RFQC-2026-000000152](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-40900-RFQC-2026-000000152&sourceSystemType=gpr20)

Signals with no tender (false alarms): 2021-08-25 Board of Regents of the University System of Georgia (J-385); 2021-01-13 Board of Regents of the University System of Georgia (J-369); 2018-07-16 Board of Regents of the University System of Georgia (J-336).
Tenders with no signal (misses): [ga-gpr:PE-47200-RFQ-2027-000000153](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000153&sourceSystemType=gpr20) 2026-08-25; [ga-gpr:PE-47200-RFQ-2027-000000152](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000152&sourceSystemType=gpr20) 2026-08-18; [ga-gpr:PE-40900-RFQC-2027-000000220](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-40900-RFQC-2027-000000220&sourceSystemType=gpr20) 2026-07-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-06-10 to 2026-08-25; plus lab/corpus_extra/w4us-ga-usg-construction-solicitations.jsonl (144 tenders). Thresholds: lab/bench.py, top of file.
