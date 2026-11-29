# PARTIAL: North Carolina: STIP number in the Central Letting files (two dated lists)

**Idea.** North Carolina gives every programmed transport project a STIP number and a construction year; the Central Letting files quote the same number when the job goes to bid.
**Rule.** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** NCDOT STIP project list (SharePoint list TIP, 2016-2025 STIP) plus the 2018-2027 STIP workbook

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2015-07-03: before 20% (273 of 1351), after 5.9% (25 of 421))

| | |
|---|---|
| Signals | 1899 in the file, 1772 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 298 of 1772 (95% interval 15% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=1772) |
| Baseline 2: matched organisations without the signal | 32% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.17 (95% interval 2.96 to 3.39) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 473 codes ever seen in a notice |
| Lead time (signal to tender) | median 844.0 days; middle half 390.8 to 1372.2; 99% at least 30 days ahead (n=298) |
| Real tenders in scope | 5510; caught 935 (17%); missed 4575 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1772 | 15% (261) | 15% (810 of 5510) | 1.00 |
| balanced | 548 | 1772 | 17% (298) | 17% (935 of 5510) | 1.00 |
| wide | 730 | 1645 | 19% (309) | 18% (994 of 5510) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1772 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 15% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 473 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 844.0 days (need 30)
- FAIL **holds after the cut date**: cut 2015-07-03: before 20% (273 of 1351), after 5.9% (25 of 421)

## Leakage
- Signals with any linked tender: 473. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1899. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 473; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2015-07-03: before 20% (273 of 1351), after 5.9% (25 of 421). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-07-03: North Carolina Department of Transportation, SR 1324 (CROOKED RUN ROAD), PENDER: REPLACE BRIDGE 700203 OVER SILL'S CREEK. (NCDOT-STIP-B-5304). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(961))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2019-07-03.  
  **Happened** 2017-10-24, 844 days later: North Carolina Department of Transportation, B-5304, 46018.3.1, C203983 21Nov003.EBS. [ncdot:3116](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(3116))
- **Saw** 2015-07-03: North Carolina Department of Transportation, I-85, GUILFORD: SR 1113 (KIVETT DRIVE) TO 0.4 MILE NORTH OF I-85 BUSINESS IN HIGH POINT. PAVEMENT REHABILITATION. (NCDOT-STIP-I-5789). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(1065))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2019-07-03.  
  **Happened** 2016-07-19, 382 days later: North Carolina Department of Transportation, I-5738, I-5789, I-5821, 53029.3.1, C203914 16Aug005.EBS. [ncdot:2422](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(2422))
- **Saw** 2015-07-03: North Carolina Department of Transportation, NC 211, BRUNSWICK: SR 1500 (MIDWAY ROAD) TO NC 87. WIDEN TO MULTI-LANES. (NCDOT-STIP-R-5021). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(1099))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2019-07-03.  
  **Happened** 2019-03-25, 1361 days later: North Carolina Department of Transportation, R-5021, 41582.3.1, C204123  Brunswick R-5021 C204123 Withdrawal from April 16 2019 Letting.pdf. [ncdot:4066](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(4066))
- **Saw** 2015-07-03: North Carolina Department of Transportation, I-85, ROWAN: US 601 TO 0.5 MILE SOUTH OF US 52 IN SALISBURY. PAVEMENT REHABILITATION. (NCDOT-STIP-I-5741). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(440))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2017-07-02.  
  **Happened** 2016-01-19, 200 days later: North Carolina Department of Transportation, I-5741, 52022.3.1, C203814 16Feb008.EBS. [ncdot:2089](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(2089))
- **Saw** 2015-07-03: North Carolina Department of Transportation, US 117, WILSON: REPLACE BRIDGE 970047 OVER SEABOARD COAST LINE RAILROAD. (NCDOT-STIP-B-5666). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(2571))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2024-07-02.  
  **Happened** 2021-07-20, 2209 days later: North Carolina Department of Transportation, B-5666, 45621.3.1, C204536 Wilson_C204536.pdf. [ncdot:4953](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(4953))

Signals with no tender (false alarms): 2015-07-03 North Carolina Department of Transportation (NCDOT-STIP-AV-5707); 2015-07-03 North Carolina Department of Transportation (NCDOT-STIP-R-5712); 2015-07-03 North Carolina Department of Transportation (NCDOT-STIP-EB-5772).
Tenders with no signal (misses): [ncdot:7760](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(7760)) 2026-11-19; [ncdot:7755](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(7755)) 2026-11-17; [ncdot:7756](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(7756)) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2012-12-18 to 2026-11-19; plus lab/corpus_extra/w4ca-us-nc-stip-two-lists.jsonl (7298 tenders). Thresholds: lab/bench.py, top of file.
