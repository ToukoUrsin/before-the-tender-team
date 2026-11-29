# PARTIAL: North Carolina: STIP number in the Central Letting files

**Idea.** North Carolina gives every programmed transport project a STIP number and a construction year; the Central Letting files quote the same number when the job goes to bid.
**Rule.** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** NCDOT STIP project list (SharePoint list TIP, 2016-2025 STIP)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2015-07-03: before 20% (273 of 1351), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 1351 in the file, 1351 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 273 of 1351 (95% interval 18% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=1351) |
| Baseline 2: matched organisations without the signal | 28% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.61 (95% interval 3.31 to 3.93) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 408 codes ever seen in a notice |
| Lead time (signal to tender) | median 823.0 days; middle half 382.0 to 1336.0; 99% at least 30 days ahead (n=273) |
| Real tenders in scope | 5510; caught 854 (16%); missed 4656 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1351 | 18% (238) | 13% (737 of 5510) | 1.00 |
| balanced | 548 | 1351 | 20% (273) | 16% (854 of 5510) | 1.00 |
| wide | 730 | 1280 | 22% (280) | 16% (905 of 5510) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1351 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 22% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 408 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 823.0 days (need 30)
- FAIL **holds after the cut date**: cut 2015-07-03: before 20% (273 of 1351), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 408. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1351. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 408; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2015-07-03: before 20% (273 of 1351), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-07-03: North Carolina Department of Transportation, NC 12, DARE,HYDE: CONSTRUCT RIVER CLASS FERRY. (NCDOT-STIP-F-5700). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(1332))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2020-07-02.  
  **Happened** 2017-10-03, 823 days later: North Carolina Department of Transportation, F-5700, 52016.3.1, C204082 Dare.pdf. [ncdot:3103](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(3103))
- **Saw** 2015-07-03: North Carolina Department of Transportation, I-40, PENDER: I-40 TO US 421. PAVEMENT REHABILITATION. (NCDOT-STIP-I-5760). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(799))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2018-07-03.  
  **Happened** 2016-07-19, 382 days later: North Carolina Department of Transportation, I-5760, 52038.3.1, C203868 16Aug003.EBS. [ncdot:2419](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(2419))
- **Saw** 2015-07-03: North Carolina Department of Transportation, US 21 BUSINESS, YADKIN: REPLACE BRIDGE 980059 OVER JONESVILLE CREEK. (NCDOT-STIP-B-4979). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(1554))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2021-07-02.  
  **Happened** 2019-02-28, 1336 days later: North Carolina Department of Transportation, B-4979, 39899.3.1, C204180 Yadkin B-4979 C204180 Withdrawal from March 19, 2019 Letting.pdf. [ncdot:4010](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(4010))
- **Saw** 2015-07-03: North Carolina Department of Transportation, I-85, ROWAN: US 601 TO 0.5 MILE SOUTH OF US 52 IN SALISBURY. PAVEMENT REHABILITATION. (NCDOT-STIP-I-5741). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(440))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2017-07-02.  
  **Happened** 2016-01-19, 200 days later: North Carolina Department of Transportation, I-5741, 52022.3.1, C203814 16Feb008.EBS. [ncdot:2089](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(2089))
- **Saw** 2015-07-03: North Carolina Department of Transportation, US 29 / US 70 / US 220 (O'HENRY BOULEVARD), GUILFORD: I-40 / BUSINESS 85 TO SOUTH OF FLORIDA STREET IN GREENSBORO. ADD LANE ON I-40 / BUSINESS 85 EASTBOUND RAMP ONTO NORTHBOUND US 29 / US 70 / US 220  (NCDOT-STIP-U-5754). [source](https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(2160))  
  **Predicted** If the NCDOT STIP list programmes construction of a project for fiscal year Y, expect a Central Letting file quoting its STIP number within 548 days either side of 1 January Y. Window closes 2022-07-03.  
  **Happened** 2021-10-19, 2300 days later: North Carolina Department of Transportation, U-5754, 54034.3.2, C204665 16Nov006.ebsx. [ncdot:5010](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(5010))

Signals with no tender (false alarms): 2015-07-03 North Carolina Department of Transportation (NCDOT-STIP-AV-5707); 2015-07-03 North Carolina Department of Transportation (NCDOT-STIP-I-5818); 2015-07-03 North Carolina Department of Transportation (NCDOT-STIP-B-5875).
Tenders with no signal (misses): [ncdot:7760](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(7760)) 2026-11-19; [ncdot:7755](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(7755)) 2026-11-17; [ncdot:7756](https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items(7756)) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2012-12-18 to 2026-11-19; plus lab/corpus_extra/w4ca-us-nc-stip.jsonl (7298 tenders). Thresholds: lab/bench.py, top of file.
