# PROVEN: ADB: infrastructure project enters the pipeline and its number is not yet on the tender list (dates scored 140 days late), then the first invitation for bids filed under the project number

**Idea.** Robustness copy of w4df-adb-pipeline-infra-new-first-call: every signal date is moved 140 days later, past the largest delay seen between the Document Date and the day the file was put on adb.org.
**Rule.** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB project documents list, type "Initial Poverty and Social Analysis"

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 343 in the file, 307 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 73 of 307 (95% interval 19% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 50% (organisation level; after the signal: 75%; n=177) |
| Baseline 2: matched organisations without the signal | 45% (247 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.51 (95% interval 1.27 to 1.79) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.69 (95% interval 1.40 to 2.03) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 114 codes ever seen in a notice |
| Lead time (signal to tender) | median 535.0 days; middle half 233.0 to 831.0; 92% at least 30 days ahead (n=73) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 333 | 17% (58) | n/a (0 of 0) | 1.32 |
| balanced | 1095 | 307 | 24% (73) | n/a (0 of 0) | 1.51 |
| wide | 1460 | 243 | 26% (64) | n/a (0 of 0) | 1.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 307 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 19% to 29% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 101 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.51 (95% interval 1.27 to 1.79) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 343 of 343 dates are estimates; scored 140 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 535.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-03: before 21% (45 of 215), after 30% (28 of 92)

## Leakage
- Signals with any linked tender: 101. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.4%). Signals dated by an archive copy or an estimate: 343. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 114; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 13.

## Out of time
- cut 2022-03-03: before 21% (45 of 215), after 30% (28 of 92). Holds.

## Organisations
- 343 organisations in the signals, 203 found as buyers in the corpus (112 exact name, 0 by name inside name, 91 by key words, 0 by national id); 140 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-02-22: ADB project 51423-002, ADB posts the first concept-stage document: Vegetable Production and Irrigated Agriculture: Initial Poverty and Social Analysis (51423-002). [source](https://www.adb.org/projects/documents/mon-51423-002-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-02-21.  
  **Happened** 2021-06-02, 831 days later: ADB project 51423-002, 51423-002: Loan 3895-MON: Vegetable Production and Irrigated Agriculture Project (CW 1-1). [adb:705276](https://www.adb.org/sites/default/files/tenders/mon3895-cw-1-1.pdf)
- **Saw** 2019-10-28: ADB project 52103-001, ADB posts the first concept-stage document: Support for Inclusive Education: Initial Poverty and Social Analysis (52103-001). [source](https://www.adb.org/projects/documents/mon-52103-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2022-10-27.  
  **Happened** 2022-06-30, 976 days later: ADB project 52103-001, 52103-001: Grant 9208-MON: Support for Inclusive Education Project (W001). [adb:806866](https://www.adb.org/sites/default/files/tenders/mon52103-001-w001-ifb.pdf)
- **Saw** 2021-04-30: ADB project 54149-001, ADB posts the first concept-stage document: Punjab Sustainable Highway Development Project: Initial Poverty and Social Analysis (54149-001). [source](https://www.adb.org/projects/documents/pak-54149-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2024-04-29.  
  **Happened** 2022-10-17, 535 days later: ADB project 54149-001, 54149-001: 54149-PAK: Punjab Arterial Roads Improvement Project (PARIP) / Punjab Sustainable Highway Development Project (PSHDP) [PSHDP/OCB/CW- 01] (Co-financed by AIIB). [adb:832416](https://www.adb.org/sites/default/files/tenders/pak54149-cw-01-ifb-ext.pdf)
- **Saw** 2023-06-20: ADB project 56283-001, ADB posts the first concept-stage document: Climate Resilient Brahmaputra Integrated Flood and Riverbank Erosion Risk Management Project in Assam: Initial Poverty and Social Analysis (56283-001). [source](https://www.adb.org/projects/documents/ind-56283-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2026-06-19.  
  **Happened** 2023-08-14, 55 days later: ADB project 56283-001, 56283-001: 56283-IND: Climate Resilient Brahmaputra Integrated Flood and Riverbank Erosion Risk Management Project in Assam [G-01 (A)]. [adb:901886](https://www.adb.org/sites/default/files/tenders/ind56283-g-01-ifb.pdf)
- **Saw** 2023-09-12: ADB project 54272-001, ADB posts the first concept-stage document: Climate-Smart Water Management Improvement Project: Initial Poverty and Social Analysis (54272-001). [source](https://www.adb.org/projects/documents/uzb-54272-001-ipsa)  
  **Predicted** If ADB posts the initial poverty and social analysis of a project whose title names infrastructure and whose number is not yet in any invitation for bids, expect an invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 1,095 days. Window closes 2026-09-11.  
  **Happened** 2024-05-02, 233 days later: ADB project 54272-001, 54272-001: Project No. 54272-UZB: Climate-Smart Water Management Improvement Project [CSWMP-DB-01]. [adb:964876](https://www.adb.org/sites/default/files/tenders/uzb54272-cswmp-db-01-ifb-original.pdf)

Signals with no tender (false alarms): 2020-04-15 ADB project 38349-029 (38349-029); 2019-03-27 ADB project 52300-001 (52300-001); 2020-11-17 ADB project 54074-001 (54074-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-06 to 2026-11-27; plus lab/corpus_extra/w4df-adb-notices.jsonl (4856 tenders). Thresholds: lab/bench.py, top of file.
