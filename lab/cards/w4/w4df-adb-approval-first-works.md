# PARTIAL: ADB: investment project approved, then the first works notice filed under the project number

**Idea.** When the Asian Development Bank approves an investment project, the first international works notice filed under that project number follows within two years.
**Rule.** If ADB approves an investment project, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ADB IATI activity files (CC BY)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (132 of 283 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.57 (95% interval 1.37 to 1.80) over a baseline of 43%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 672 in the file, 502 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 134 of 502 (95% interval 23% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 68%; n=366) |
| Baseline 2: matched organisations without the signal | 27% (71 control organisations) |
| Same organisations, same length of time just before the signal | 55% |
| Lift over random days | 1.57 (95% interval 1.37 to 1.80) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.41 (95% interval 1.79 to 3.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 132 of 283 codes ever seen in a notice |
| Lead time (signal to tender) | median 277.5 days; middle half 94.0 to 439.2; 93% at least 30 days ahead (n=134) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 584 | 18% (104) | n/a (0 of 0) | 1.47 |
| balanced | 730 | 502 | 27% (134) | n/a (0 of 0) | 1.57 |
| wide | 1095 | 417 | 30% (125) | n/a (0 of 0) | 1.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 502 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 23% to 31% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 132 of 283 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.57 (95% interval 1.37 to 1.80) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 277.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-27: before 24% (86 of 351), after 32% (48 of 151)

## Leakage
- Signals with any linked tender: 283. Tender on or before the signal (and none after): 72. Same procedure as the signal: 0. Share not ahead: 25%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 283; already in a notice on or before the signal date: 132; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-09-27: before 24% (86 of 351), after 32% (48 of 151). Holds.

## Organisations
- 672 organisations in the signals, 501 found as buyers in the corpus (269 exact name, 2 by name inside name, 230 by key words, 0 by national id); 171 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-01-09: ADB project 48158-002, ADB approves Provincial Water Supply and Sanitation Project (construction; executing agency: Ministry of Industry, Science, Technology and Innovation) (48158-002). [source](https://www.adb.org/projects/48158-002/main)  
  **Predicted** If ADB approves an investment project, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2020-01-09.  
  **Happened** 2018-02-19, 41 days later: ADB project 48158-002, 48158-002: 8335-CAM: Provincial Water Supply and Sanitation Project [MPWT/PWSSP/ICB/CW01] - CORRIGENDUM. [adb:402566](https://www.adb.org/sites/default/files/tenders/cam8335-pwssp-mpwt-01-ifb-corr.pdf)
- **Saw** 2019-10-30: ADB project 50236-002, ADB approves Sustainable Rural Infrastracture & Watershed Management Sector Project (construction; executing agency: Ministry of Agriculture and Forestry (MAF)) (50236-002). [source](https://www.adb.org/projects/50236-002/main)  
  **Predicted** If ADB approves an investment project, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2021-10-29.  
  **Happened** 2021-05-28, 576 days later: ADB project 50236-002, 50236-002: Grant 0659; Loan 3817-LAO: Sustainable Rural Infrastructure and Watershed Management Sector Project [OP3-CW01-HW/MC/SC]. [adb:704376](https://www.adb.org/sites/default/files/tenders/lao0659-3817-op3-cw01-hw-mc-sc-ifb.pdf)
- **Saw** 2020-03-15: ADB project 40540-018, ADB approves South Asia Subregional Economic Cooperation Dhaka-Northwest Corridor Road Project, Phase 2-Tranche 2 (transport; executing agency: Roads and Highways Department) (40540-018). [source](https://www.adb.org/projects/40540-018/main)  
  **Predicted** If ADB approves an investment project, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2022-03-15.  
  **Happened** 2020-06-15, 92 days later: ADB project 40540-018, 40540-018: Loan 3883-BAN: South Asia Subregional Economic Cooperation Dhaka-Northwest Corridor Road Project, Phase 2 [SASEC-2/ICB/WP-05]. [adb:612266](https://www.adb.org/sites/default/files/tenders/ban3883-wp-05-ifb-ext.pdf)
- **Saw** 2023-12-15: ADB project 51126-004, ADB approves Sindh Secondary Education Improvement Project (other; executing agency: School Education and Literacy Department, Government of Sindh) (51126-004). [source](https://www.adb.org/projects/51126-004/main)  
  **Predicted** If ADB approves an investment project, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-12-14.  
  **Happened** 2024-09-16, 276 days later: ADB project 51126-004, LOAN 51126-004 (PAK): Sindh Secondary Education Improvement Project – Additional Financing (CORRIGENDUM). [adb:1007481](https://www.adb.org/sites/default/files/tenders/28-oct-pak4409-cw01-ifb-corrigendum-2.pdf)
- **Saw** 2023-12-15: ADB project 55236-001, ADB approves Developing Resilient Environments and Advancing Municipal Services in Punjab Project (construction; executing agency: Housing,Urban Devt.& Public Health Engrng Dept.) (55236-001). [source](https://www.adb.org/projects/55236-001/main)  
  **Predicted** If ADB approves an investment project, expect a works invitation for bids filed under that project number in the ADB tender list (adb.org/projects/tenders) within 730 days. Window closes 2025-12-14.  
  **Happened** 2025-02-24, 437 days later: ADB project 55236-001, 55236-001 : Loan No. 4396-PAK (COL): Developing Resilient Environments and Advancing Municipal Services in Punjab Project. [adb:1036866](https://www.adb.org/sites/default/files/tenders/pak4396-dreams-i-cw-02a-rwasa-ifb-ext4.pdf)

Signals with no tender (false alarms): 2024-04-20 ADB project 34418-025 (34418-025); 2021-05-28 ADB project 50301-004 (50301-004); 2021-10-26 ADB project 53264-001 (53264-001).

Corpus: 4,720,359 notices (2,120,847 calls), 2017-02-09 to 2026-11-17; plus lab/corpus_extra/w4df-adb-works-notices.jsonl (1517 tenders). Thresholds: lab/bench.py, top of file.
