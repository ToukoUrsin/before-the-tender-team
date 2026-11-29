# PROVEN: New York: FTA grant that names a facility or track job -> the transit authority's solicitation for it

**Idea.** The federal grant record names the facility; the authority then advertises the job. Check whether the grant really comes first.
**Rule.** When an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object in the New York State Contract Reporter within 24 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** USAspending.gov, FTA assistance listings 20.500, 20.507, 20.525, 20.526, 20.532

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50 in the file, 34 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 19 of 34 (95% interval 39% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 56%; n=34) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 2.33 (95% interval 1.20 to 4.52) |
| Lift over matched organisations | 39.00 (95% interval 2.45 to 621.02) |
| Lead time (signal to tender) | median 288.0 days; middle half 139.5 to 534.0; 90% at least 30 days ahead (n=19) |
| Real tenders in scope | 7330; caught 25 (0.3%); missed 7305 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 44 | 32% (14) | 0.2% (14 of 7330) | 2.07 |
| balanced | 730 | 34 | 56% (19) | 0.3% (25 of 7330) | 2.33 |
| wide | 1095 | 24 | 58% (14) | 0.4% (28 of 7330) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 39% to 71% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.33 (95% interval 1.20 to 4.52) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 39.00 (95% interval 2.45 to 621.02) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 50 of 50 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 288.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-23: before 54% (13 of 24), after 60% (6 of 10)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 50. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-23: before 54% (13 of 24), after 60% (6 of 10). Holds.

## Organisations
- 5 organisations in the signals, 5 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-09-28: Rochester-Genesee Regional Transportation Authority, construction of a facility to service buses (taken to be the Advanced Environmental Service Building: link likely, not certain) (FTA grant NY-2017-039, assistance listing 20.526, USD 16,926,965) (NY-2017-039-2). [source](https://www.usaspending.gov/award/ASST_NON_NY-2017-039_069)  
  **Predicted** When an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object in the New York State Contract Reporter within 24 months. Window closes 2019-09-28.  
  **Happened** 2018-07-13, 288 days later: Rochester-Genesee Regional Transportation Authority, Design Build Services for Advanced Environmental Service Building. [nyscr:2045447](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2045447)
- **Saw** 2019-08-25: Capital District Transportation Authority, bus washer replacement (FTA grant NY-2019-025, assistance listing 20.526, USD 1,160,000) (NY-2019-025-16). [source](https://www.usaspending.gov/award/ASST_NON_NY-2019-025_069)  
  **Predicted** When an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object in the New York State Contract Reporter within 24 months. Window closes 2021-08-24.  
  **Happened** 2021-01-19, 513 days later: Capital District Transportation Authority, Troy Division & Schenectady Division Bus Wash Replacement. [nyscr:2071819](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2071819)
- **Saw** 2023-09-16: Rochester-Genesee Regional Transportation Authority, hydrogen fueling infrastructure (FTA grant NY-2023-055, assistance listing 20.526, USD 7,043,331) (NY-2023-055-6). [source](https://www.usaspending.gov/award/ASST_NON_NY-2023-055_069)  
  **Predicted** When an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object in the New York State Contract Reporter within 24 months. Window closes 2025-09-15.  
  **Happened** 2023-10-13, 27 days later: Rochester-Genesee Regional Transportation Authority, Construction to Prep for Hydrogen Fueler Install. [nyscr:2102868](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2102868)
- **Saw** 2023-12-04: Metropolitan Transportation Authority, Second Avenue Subway phase 2: three new stations (FTA grant NY-2023-106, assistance listing 20.500, USD 1,561,347,167) (NY-2023-106-44). [source](https://www.usaspending.gov/award/ASST_NON_NY-2023-106_069)  
  **Predicted** When an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object in the New York State Contract Reporter within 24 months. Window closes 2025-12-03.  
  **Happened** 2024-04-18, 136 days later: Metropolitan Transportation Authority, C26202 DESIGN-BUILD SERVICES FOR SECOND AVENUE SUBWAY, PHASE 2 – TUNNELING AND STRUCTURAL SHELL. [nyscr:2109114](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2109114)
- **Saw** 2024-08-19: Rochester-Genesee Regional Transportation Authority, design of an RTS Access facility (FTA grant NY-2024-018, assistance listing 20.507, USD 23,319,271) (NY-2024-018-8). [source](https://www.usaspending.gov/award/ASST_NON_NY-2024-018_069)  
  **Predicted** When an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object in the New York State Contract Reporter within 24 months. Window closes 2026-08-19.  
  **Happened** 2026-05-19, 638 days later: Rochester-Genesee Regional Transportation Authority, RTS Access Facility Design . [nyscr:2135291](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2135291)

Signals with no tender (false alarms): 2016-07-28 Rochester-Genesee Regional Transportation Authority (NY-2016-007-1); 2024-10-06 Capital District Transportation Authority (NY-2024-051-23); 2023-09-07 Central New York Regional Transportation Authority (NY-2023-038-40).
Tenders with no signal (misses): [nyscr:2141252](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2141252) 2026-11-27; [nyscr:2141189](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2141189) 2026-11-25; [nyscr:2141195](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2141195) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2004-03-15 to 2026-11-27; plus lab/corpus_extra/w4us-ny-nyscr-transit.jsonl (29614 tenders). Thresholds: lab/bench.py, top of file.
