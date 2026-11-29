# PARTIAL: New York City: capital project ID in the City Record solicitation

**Idea.** New York City publishes every capital project with an ID in its Capital Commitment Plan; two agencies put that ID in the title of the City Record solicitation.
**Rule.** If the NYC Capital Commitment Plan lists a project ID under the Department of Design and Construction or Environmental Protection, expect a City Record solicitation naming that ID within 1825 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** NYC OMB Capital Commitment Plan, Capital Project Detail Data (NYC Open Data wa2y-rh4b)

**Verdict: PARTIAL.** fails: hit rate (1.9%, 95% interval 1.3% to 2.7% (lower end must reach 10%)); fails: the code is not in tenders before the signal (11 of 75 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 1804 in the file, 1644 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.9%: 31 of 1644 (95% interval 1.3% to 2.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=176) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 11 of 75 codes ever seen in a notice |
| Lead time (signal to tender) | median 987.0 days; middle half 330.5 to 1353.5; 97% at least 30 days ahead (n=31) |
| Real tenders in scope | 1220; caught 47 (3.9%); missed 1173 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 1804 | 1.4% (25) | 2.1% (25 of 1220) | 1.00 |
| balanced | 1825 | 1644 | 1.9% (31) | 3.9% (47 of 1220) | 1.00 |
| wide | 2190 | 1539 | 2.1% (32) | 4.3% (52 of 1220) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1644 scoreable signals (need 30)
- FAIL **hit rate**: 1.9%, 95% interval 1.3% to 2.7% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 11 of 75 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 987.0 days (need 30)
- PASS **holds after the cut date**: cut 2019-04-25: before 1.4% (19 of 1328), after 3.8% (12 of 316)

## Leakage
- Signals with any linked tender: 75. Tender on or before the signal (and none after): 10. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 1 (3.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 75; already in a notice on or before the signal date: 11; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2019-04-25: before 1.4% (19 of 1328), after 3.8% (12 of 316). Holds.

## Organisations
- 2 organisations in the signals, 2 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-04-25: Design and Construction, Sanitary and Storm Sewer in West Castor Place between Alvers (REPLACEMENT OR AUGMENTATION OF EXISTING SYSTEMS) (NYC-CP-SER200258). [source](https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=SER200258&pub_date=20190425)  
  **Predicted** If the NYC Capital Commitment Plan lists a project ID under the Department of Design and Construction or Environmental Protection, expect a City Record solicitation naming that ID within 1825 days. Window closes 2024-04-23.  
  **Happened** 2022-01-06, 987 days later: Design and Construction, 85021B0132 - SER200258 THE CONSTRUCTION OF STORM AND SANITARY SEWER AND APPURTENANCES IN WEST CASTOR PLACE. [nyccr:20211230132](https://a856-cityrecord.nyc.gov/RequestDetail/20211230132)
- **Saw** 2019-04-25: Design and Construction, Reconstruct Hurricane Sandy Damaged Bomb Sq bldg (POLICE FACILITIES) (NYC-CP-SANDBOMB). [source](https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=SANDBOMB&pub_date=20190425)  
  **Predicted** If the NYC Capital Commitment Plan lists a project ID under the Department of Design and Construction or Environmental Protection, expect a City Record solicitation naming that ID within 1825 days. Window closes 2024-04-23.  
  **Happened** 2022-12-23, 1338 days later: Design and Construction, SANDBOMB: NYPD Bomb Squad Building. [nyccr:20221216106](https://a856-cityrecord.nyc.gov/RequestDetail/20221216106)
- **Saw** 2019-04-25: Design and Construction, NEW 116TH PCT (POLICE FACILITIES) (NYC-CP-PO002116). [source](https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=PO002-116&pub_date=20190425)  
  **Predicted** If the NYC Capital Commitment Plan lists a project ID under the Department of Design and Construction or Environmental Protection, expect a City Record solicitation naming that ID within 1825 days. Window closes 2024-04-23.  
  **Happened** 2019-10-08, 166 days later: Design and Construction, PO002-116 (REBID). [nyccr:20191008044](https://a856-cityrecord.nyc.gov/RequestDetail/20191008044)
- **Saw** 2019-04-25: Environmental Protection, WEST BRANCH AUXILIARY DAM-CREEP REMEDIATION (WATER QUALITY PRESERVATION) (NYC-CP-CRO534). [source](https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=CRO-534&pub_date=20190425)  
  **Predicted** If the NYC Capital Commitment Plan lists a project ID under the Department of Design and Construction or Environmental Protection, expect a City Record solicitation naming that ID within 1825 days. Window closes 2024-04-23.  
  **Happened** 2023-09-05, 1594 days later: Environmental Protection, Bid Extension: 82623B0030-BEDC - CRO-534 West Branch Auxiliary Dam Slope Safety Improvements. [nyccr:20230804124](https://a856-cityrecord.nyc.gov/RequestDetail/20230804124)
- **Saw** 2021-08-05: Environmental Protection, Watershed WRRFs RBC Replacement (WATER QUALITY PRESERVATION) (NYC-CP-CAT506). [source](https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=CAT-506&pub_date=20210805)  
  **Predicted** If the NYC Capital Commitment Plan lists a project ID under the Department of Design and Construction or Environmental Protection, expect a City Record solicitation naming that ID within 1825 days. Window closes 2026-08-04.  
  **Happened** 2022-06-03, 302 days later: Environmental Protection, Bid Extension: CAT-506 Preliminiary design, design and design services during contruction. [nyccr:20220412119](https://a856-cityrecord.nyc.gov/RequestDetail/20220412119)

Signals with no tender (false alarms): 2019-04-25 Design and Construction (NYC-CP-HH112PJBO); 2019-04-25 Design and Construction (NYC-CP-HWMWTCA8B); 2019-04-25 Design and Construction (NYC-CP-HED559).
Tenders with no signal (misses): [nyccr:20261117023](https://a856-cityrecord.nyc.gov/RequestDetail/20261117023) 2026-11-24; [nyccr:20261116019](https://a856-cityrecord.nyc.gov/RequestDetail/20261116019) 2026-11-20; [nyccr:20261106026](https://a856-cityrecord.nyc.gov/RequestDetail/20261106026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-02 to 2026-11-27; plus lab/corpus_extra/w4ca-us-nyc-capital.jsonl (15568 tenders). Thresholds: lab/bench.py, top of file.
