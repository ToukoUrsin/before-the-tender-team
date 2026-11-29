# DEAD: USA, Georgia: later-year line (construction or equipment money) in the Board of Regents capital budget request before a solicitation for that university building

**Idea.** The same capital request also lists projects that already had design money and now ask for construction or equipment money. Their design and construction-manager solicitations mostly came the year before, so the line should not predict a new solicitation.
**Rule.** If the Board of Regents capital request lists a project under Construction or Equipment (later-year money), expect a design or construction solicitation carrying its J-number in the Georgia Procurement Registry within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Board of Regents of the University System of Georgia, board meeting agenda, appendix "Fiscal Year 20XX Capital Request"

**Verdict: DEAD.** not ahead of the tender: 86% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 125 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 16 of 117 (95% interval 8.6% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=117) |
| Baseline 2: matched organisations without the signal | 16% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.98 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 6.09 (95% interval 4.05 to 9.16) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 106 of 115 codes ever seen in a notice |
| Lead time (signal to tender) | median 18.5 days; middle half 7.5 to 192.0; 44% at least 30 days ahead (n=16) |
| Real tenders in scope | 329; caught 32 (9.7%); missed 297 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: request category: every later-year line / Construction and Equipment / Construction only
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 63 | 22% (14) | 9.1% (30 of 329) | 1.00 |
| balanced | 0.6 | 117 | 14% (16) | 9.7% (32 of 329) | 1.00 |
| wide | 0.0 | 118 | 14% (16) | 9.7% (32 of 329) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 117 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 8.6% to 21% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 106 of 115 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.98 to 1.02) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 86% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.5 days (need 30)
- FAIL **holds after the cut date**: cut 2021-08-10: before 19% (16 of 83), after 0% (0 of 34)

## Leakage
- Signals with any linked tender: 115. Tender on or before the signal (and none after): 99. Same procedure as the signal: 0. Share not ahead: 86%.
- Hits inside 7 days: 4 (25%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 115; already in a notice on or before the signal date: 106; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2021-08-10: before 19% (16 of 83), after 0% (0 of 34). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-09-15: Board of Regents of the University System of Georgia, FY2017 capital request, Construction: Atlanta Metropolitan State College - Student Services & Success Center | requested 6,500,000 USD | sector other_university (J-273). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a project under Construction or Equipment (later-year money), expect a design or construction solicitation carrying its J-number in the Georgia Procurement Registry within 365 days. Window closes 2016-09-14.  
  **Happened** 2015-09-17, 2 days later: Board of Regents of the University System of Georgia, CM-at-Risk, Atlanta Metropolitan State College. [ga-gpr:J-273-CM](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1640900J-273-CM&sourceSystemType=doas)
- **Saw** 2016-09-14: Board of Regents of the University System of Georgia, FY2018 capital request, Construction: Clayton State University - Academic Core Renovations | requested 6,900,000 USD | sector other_university (J-272). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a project under Construction or Equipment (later-year money), expect a design or construction solicitation carrying its J-number in the Georgia Procurement Registry within 365 days. Window closes 2017-09-14.  
  **Happened** 2017-07-21, 310 days later: Board of Regents of the University System of Georgia, GC Svcs - Academic Core Renovation - Phase II. [ga-gpr:J-272B-GC](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1840900J-272B-GC&sourceSystemType=doas)
- **Saw** 2018-09-11: Board of Regents of the University System of Georgia, FY2020 capital request, Equipment: Columbus State University - Schwob Memorial Library Renovation and Addition | requested 600,000 USD | sector other_university (J-312). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a project under Construction or Equipment (later-year money), expect a design or construction solicitation carrying its J-number in the Georgia Procurement Registry within 365 days. Window closes 2019-09-11.  
  **Happened** 2019-03-04, 174 days later: Board of Regents of the University System of Georgia, Schwob Memorial Library Renovation & Addition. [ga-gpr:J-312](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=1947200J-312&sourceSystemType=doas)
- **Saw** 2020-08-11: Board of Regents of the University System of Georgia, FY2022 capital request, Construction: University of Georgia - Poultry Science Complex, Phase I | requested 21,700,000 USD | sector science_lab_research (J-364). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a project under Construction or Equipment (later-year money), expect a design or construction solicitation carrying its J-number in the Georgia Procurement Registry within 365 days. Window closes 2021-08-11.  
  **Happened** 2020-08-27, 16 days later: Board of Regents of the University System of Georgia, Poultry Science Complex, Phase I. [ga-gpr:J-364-DP](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2147200J-364-DP&sourceSystemType=doas)
- **Saw** 2020-08-11: Board of Regents of the University System of Georgia, FY2022 capital request, Construction: Valdosta State University - Performing Arts Center | requested 12,400,000 USD | sector other_university (J-366). [source](https://www.usg.edu/regents/meetings)  
  **Predicted** If the Board of Regents capital request lists a project under Construction or Equipment (later-year money), expect a design or construction solicitation carrying its J-number in the Georgia Procurement Registry within 365 days. Window closes 2021-08-11.  
  **Happened** 2020-08-17, 6 days later: Board of Regents of the University System of Georgia, Performing Arts Center. [ga-gpr:J-366-PM](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2147200J-366-PM&sourceSystemType=doas)

Signals with no tender (false alarms): 2015-09-15 Board of Regents of the University System of Georgia (GAREQ-FY2017-001); 2017-08-08 Board of Regents of the University System of Georgia (J-314); 2021-08-10 Board of Regents of the University System of Georgia (J-378).
Tenders with no signal (misses): [ga-gpr:PE-47200-RFQ-2027-000000164](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000164&sourceSystemType=gpr20) 2026-11-11; [ga-gpr:PE-47200-RFQ-2027-000000157](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000157&sourceSystemType=gpr20) 2026-09-01; [ga-gpr:PE-47200-RFQ-2027-000000153](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2027-000000153&sourceSystemType=gpr20) 2026-08-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-04-15 to 2026-11-11; plus lab/corpus_extra/w4us-ga-usg-solicitations.jsonl (404 tenders). Thresholds: lab/bench.py, top of file.
