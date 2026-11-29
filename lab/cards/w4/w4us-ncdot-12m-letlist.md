# PROVEN: USA, North Carolina: row in the 12 Month Tentative Letting List before the Invitation to Bid for the same highway contract

**Idea.** Each month the North Carolina Department of Transportation posts a list of the projects it means to let in the next 12 months, with contract number, WBS number, county and tentative letting date. The Invitation to Bid for a letting is posted about four weeks before it.
**Rule.** If the NCDOT 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** NCDOT "12 Month Let List" PDF in the 12 Month Tentative Letting Library (connect.ncdot.gov/letting)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2055 in the file, 1080 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 626 of 1080 (95% interval 55% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=1080) |
| Baseline 2: matched organisations without the signal | 23% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 4.27 (95% interval 3.83 to 4.75) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 80 of 1508 codes ever seen in a notice |
| Lead time (signal to tender) | median 149.5 days; middle half 81.8 to 221.0; 90% at least 30 days ahead (n=626) |
| Real tenders in scope | 883; caught 335 (38%); missed 548 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how near the tentative letting is: any row / within 250 days / within 125 days
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 467 | 63% (295) | 23% (205 of 883) | 1.00 |
| balanced | 0.6 | 1080 | 58% (626) | 38% (335 of 883) | 1.00 |
| wide | 0.0 | 1797 | 45% (800) | 42% (374 of 883) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1080 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 55% to 61% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 80 of 1508 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 149.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-08: before 53% (444 of 832), after 73% (182 of 248)

## Leakage
- Signals with any linked tender: 1508. Tender on or before the signal (and none after): 42. Same procedure as the signal: 0. Share not ahead: 2.8%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1981. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1508; already in a notice on or before the signal date: 80; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-08: before 53% (444 of 832), after 73% (182 of 248). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-02-26: North Carolina Department of Transportation, tentative letting 2019-09-17 | R-5812 | C204358 | GREENE | DRAINAGE GRADING PAVING SIGNALS | US 13 BYPASS, FROM NC 58 (KINGOLD BOULEVARD) TO NC 91. WIDEN TO THREE LANES WITH CENTER TURN LANE. | WBS 46981.3.1 | estimate USD 5,301,000 | DDRL (C204358). [source](https://connect.ncdot.gov/letting/Pages/Letting-List.aspx)  
  **Predicted** If the NCDOT 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days. Window closes 2020-02-26.  
  **Happened** 2019-07-23, 147 days later: North Carolina Department of Transportation, NCDOT Letting List, letting of 2019-09-17: contract C204358 C204358 (KINGOLD BLVD) TO NC – 91.. [ncdot:2019-09-17:C204358](https://connect.ncdot.gov/letting/Central%20Letting/09-17-2019%20Central%20Letting/Sept19letlist.pdf)
- **Saw** 2020-05-30: North Carolina Department of Transportation, tentative letting 2020-07-21 | BR-0014 | C204483 | CUMBERLAND | DRAINAGE, GRADING, PAVING, STRUCTURE | BRIDGE 25 ON NC 242 OVER BEAVER DAM CREEK. REPLACE BRIDGE. | WBS 49072.3.1 | estimate USD 2,600,000 | LET (C204483). [source](https://connect.ncdot.gov/letting/Pages/Letting-List.aspx)  
  **Predicted** If the NCDOT 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days. Window closes 2021-05-30.  
  **Happened** 2021-03-23, 297 days later: North Carolina Department of Transportation, NCDOT Invitation to Bid, letting of 2021-04-20: contract C204483 CONTRACT ID : C204483 49072.3.1 DIV OFFICE CASTLE HAYNE LENGTH = 0.273 MI. [ncdot:2021-04-20:C204483](https://connect.ncdot.gov/letting/Central%20Letting/04-20-2021%20Central%20Letting/Apr21invite.pdf)
- **Saw** 2021-01-01: North Carolina Department of Transportation, tentative letting 2021-04-20 | U-5942 | C204154 | PASQUOTANK | SIGNALS | ELIZABETH CITY - SIGNAL SYSTEM | WBS 45861.3.1 | estimate USD 2,600,000 | LET (C204154). [source](https://connect.ncdot.gov/letting/Pages/Letting-List.aspx)  
  **Predicted** If the NCDOT 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days. Window closes 2022-01-01.  
  **Happened** 2021-03-23, 81 days later: North Carolina Department of Transportation, NCDOT Invitation to Bid, letting of 2021-04-20: contract C204154 CONTRACT ID : C204154 45861.3.1 DIV OFFICE EDENTON LENGTH = 20.000 MI. [ncdot:2021-04-20:C204154](https://connect.ncdot.gov/letting/Central%20Letting/04-20-2021%20Central%20Letting/Apr21invite.pdf)
- **Saw** 2025-03-14: North Carolina Department of Transportation, tentative letting 2025-07-15 | R-5600 | no contract number yet | JACKSON | DRAINAGE, GRADING, PAVING | NC 116 TO US 23 BUSINESS. FROM US 23 BUSINESS, SR 1432 (SKYLAND DRIVE) TO WEST OF MUNICIPAL DRIVE. CONSTRUCT ACCESS MANAGEMENT IMPROVEMENTS. UPGRADE ROADWAY. | WBS 45818.3.1 | estimate US (45818.3.1). [source](https://connect.ncdot.gov/letting/Pages/Letting-List.aspx)  
  **Predicted** If the NCDOT 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days. Window closes 2026-03-14.  
  **Happened** 2025-10-21, 221 days later: North Carolina Department of Transportation, NCDOT Invitation to Bid, letting of 2025-11-18: contract C205086 CONTRACT ID : C205086 45818.3.1 DIV OFFICE SYLVA LENGTH = 2.620 MI. [ncdot:2025-11-18:C205086](https://connect.ncdot.gov/letting/Central%20Letting/11-18-2025%20Central%20Letting/November%20%20Invite.pdf)
- **Saw** 2025-04-21: North Carolina Department of Transportation, tentative letting 2025-06-17 | N/A | no contract number yet | JOHNSTON | BRIDGE REHABILITATION | REHAB BRG 500608 ON SR1923 OVER NEUSE RIVER REHAB BRG 500042 ON US 70 OVER I-95 | WBS 15BPR.108.3 | estimate USD 2,600,000 | LET (15BPR.108.3). [source](https://connect.ncdot.gov/letting/Pages/Letting-List.aspx)  
  **Predicted** If the NCDOT 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days. Window closes 2026-04-21.  
  **Happened** 2025-05-22, 31 days later: North Carolina Department of Transportation, NCDOT Invitation to Bid, letting of 2025-06-17: contract C205014 CONTRACT ID : C205014 15BPR.108.3 DIV OFFICE WILSON LENGTH = 0.619 MI. [ncdot:2025-06-17:C205014](https://connect.ncdot.gov/letting/Central%20Letting/06-17-2025%20Central%20Letting/June%20Invite.pdf)

Signals with no tender (false alarms): 2019-02-26 North Carolina Department of Transportation (C204206); 2019-09-18 North Carolina Department of Transportation (C204482); 2022-01-20 North Carolina Department of Transportation (45569.3.1).
Tenders with no signal (misses): [ncdot:2027-01-19:C205235](https://connect.ncdot.gov/letting/Central%20Letting/01-19-2027%20Central%20Letting/December%20%202026%20Invite.pdf) 2026-11-19; [ncdot:2027-01-19:C205258](https://connect.ncdot.gov/letting/Central%20Letting/01-19-2027%20Central%20Letting/December%20%202026%20Invite.pdf) 2026-11-19; [ncdot:2027-01-19:C205266](https://connect.ncdot.gov/letting/Central%20Letting/01-19-2027%20Central%20Letting/December%20%202026%20Invite.pdf) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-01-23 to 2026-11-19; plus lab/corpus_extra/w4us-ncdot-invitations.jsonl (1110 tenders). Thresholds: lab/bench.py, top of file.
