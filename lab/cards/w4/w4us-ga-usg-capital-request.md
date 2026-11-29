# PROVEN: USA, Georgia: project line in the Board of Regents capital budget request before the design and construction solicitations for that university building

**Idea.** Each August or September the Board of Regents of the University System of Georgia votes on next year's capital request; the public agenda lists every building project by institution and name. Projects the legislature funds are tendered (program manager, design professional, construction manager) the following May to August under a J-number.
**Rule.** If the Board of Regents capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the Georgia Procurement Registry within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Board of Regents of the University System of Georgia, board meeting agenda, appendix "Fiscal Year 20XX Capital Request"

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 154 in the file, 145 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 81 of 145 (95% interval 48% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=145) |
| Baseline 2: matched organisations without the signal | 22% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 4.48 (95% interval 3.31 to 6.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 118 codes ever seen in a notice |
| Lead time (signal to tender) | median 304.0 days; middle half 271.0 to 338.0; 100% at least 30 days ahead (n=81) |
| Real tenders in scope | 329; caught 162 (49%); missed 167 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: request category: every first-money line / (same) / lines under Design only
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 54 | 87% (47) | 35% (115 of 329) | 1.00 |
| balanced | 0.6 | 145 | 56% (81) | 49% (162 of 329) | 1.00 |
| wide | 0.0 | 145 | 56% (81) | 49% (162 of 329) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 145 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 48% to 64% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 118 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 304.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-08: before 55% (63 of 115), after 60% (18 of 30)

## Leakage
- Signals with any linked tender: 118. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.8%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 118; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-09-08: before 55% (63 of 115), after 60% (18 of 30). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-09-15: Board of Regents of the University System of Georgia, FY2017 capital request, Design: Georgia College and State University - Historic Terrell Hall and Kilpatrick Renovations | requested 900,000 USD | sector other_university (J-294). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the Georgia Procurement Registry within 365 days. Window closes 2016-09-14.  
  **Happened** 2016-07-15, 304 days later: Board of Regents of the University System of Georgia, Historic Terrell Hall & Kilpatrick Renovations. [ga-gpr:J-294DP](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1747200J-294DP&sourceSystemType=doas)
- **Saw** 2016-09-14: Board of Regents of the University System of Georgia, FY2018 capital request, Design: Georgia Southern University - Center for Engineering & Research | requested 4,900,000 USD | sector science_lab_research (J-313). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the Georgia Procurement Registry within 365 days. Window closes 2017-09-14.  
  **Happened** 2017-05-26, 254 days later: Board of Regents of the University System of Georgia, Center for Engineering and Research. [ga-gpr:J-313-PM](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1747200J-313-PM&sourceSystemType=doas)
- **Saw** 2016-09-14: Board of Regents of the University System of Georgia, FY2018 capital request, Design: Columbus State University - Schwob Memorial Library Renovation & Addition | requested 500,000 USD | sector other_university (J-312). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the Georgia Procurement Registry within 365 days. Window closes 2017-09-14.  
  **Happened** 2017-08-29, 349 days later: Board of Regents of the University System of Georgia, Schwob Memorial Library Renovation & Addition. [ga-gpr:J-312-DP](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1847200J-312-DP&sourceSystemType=doas)
- **Saw** 2018-09-11: Board of Regents of the University System of Georgia, FY2020 capital request, Small Capital Projects: Georgia Southern University - Repurpose and Renovate PAC for Student Services (Armstrong) | requested 5,000,000 USD | sector other_university (J-354). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the Georgia Procurement Registry within 365 days. Window closes 2019-09-11.  
  **Happened** 2019-08-15, 338 days later: Board of Regents of the University System of Georgia, Repurpose & Renovate PAC for Student Services. [ga-gpr:J-354-DP](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2047200J-354-DP&sourceSystemType=doas)
- **Saw** 2023-09-08: Board of Regents of the University System of Georgia, FY2025 capital request, Design and Construction: Savannah State University - Campuswide HVAC renewal | requested 15,000,000 USD | total project cost 15,000,000 USD | sector other_university (J-437). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the Georgia Procurement Registry within 365 days. Window closes 2024-09-07.  
  **Happened** 2024-06-05, 271 days later: Board of Regents of the University System of Georgia, SSU J-437 PM Campus-wide HVAC Renewal. [ga-gpr:PE-47200-RFQ-2024-000000039](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2024-000000039&sourceSystemType=gpr20)

Signals with no tender (false alarms): 2018-09-11 Board of Regents of the University System of Georgia (J-363); 2019-09-10 Board of Regents of the University System of Georgia (J-385); 2021-08-10 Board of Regents of the University System of Georgia (J-401).
Tenders with no signal (misses): [ga-gpr:PE-47200-RFQ-2027-000000164](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000164&sourceSystemType=gpr20) 2026-11-11; [ga-gpr:PE-47200-RFQ-2027-000000157](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000157&sourceSystemType=gpr20) 2026-09-01; [ga-gpr:PE-47200-RFQ-2027-000000153](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000153&sourceSystemType=gpr20) 2026-08-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-04-15 to 2026-11-11; plus lab/corpus_extra/w4us-ga-usg-solicitations.jsonl (404 tenders). Thresholds: lab/bench.py, top of file.
