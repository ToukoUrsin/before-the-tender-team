# PARTIAL: USA, New York City: capital project in the Design phase on the Capital Projects Dashboard before the City Record solicitation quoting its project ID

**Idea.** Three times a year the city publishes the Capital Projects Dashboard data: every capital project with its ID, managing agency, current phase and forecast phase end. The Department of Design and Construction prints the same project ID in the title of its City Record solicitations.
**Rule.** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** NYC Open Data, "Capital Projects Dashboard - Citywide Budget and Schedule" (fb86-vt7u)

**Verdict: PARTIAL.** fails: hit rate (4.3%, 95% interval 2.8% to 6.6% (lower end must reach 10%)); fails: the code is not in tenders before the signal (83 of 169 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (47% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 1204 in the file, 445 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.3%: 19 of 445 (95% interval 2.8% to 6.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=445) |
| Baseline 2: matched organisations without the signal | 20% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 4.98 (95% interval 4.14 to 5.99) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 83 of 169 codes ever seen in a notice |
| Lead time (signal to tender) | median 149.0 days; middle half 61.5 to 306.5; 79% at least 30 days ahead (n=19) |
| Real tenders in scope | 167; caught 39 (23%); missed 128 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: phase: Design or Construction Procurement / Design / Design with forecast phase end within 180 days
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 251 | 7.2% (18) | 22% (37 of 167) | 1.00 |
| balanced | 0.6 | 445 | 4.3% (19) | 23% (39 of 167) | 1.00 |
| wide | 0.0 | 627 | 3.2% (20) | 29% (48 of 167) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 445 scoreable signals (need 30)
- FAIL **hit rate**: 4.3%, 95% interval 2.8% to 6.6% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 83 of 169 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 47% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 149.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-18: before 3.0% (7 of 231), after 5.6% (12 of 214)

## Leakage
- Signals with any linked tender: 169. Tender on or before the signal (and none after): 80. Same procedure as the signal: 0. Share not ahead: 47%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 288. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 169; already in a notice on or before the signal date: 83; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-09-18: before 3.0% (7 of 231), after 5.6% (12 of 214). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: HH112BVFA | Brownsville Women's Center:357 Saratoga Fire Alarm | phase Design, forecast phase end 2025-03-20 | budget USD 3389274 | sponsor DHS | SHELTERS FOR HOMELESS INDIVIDUALS (HH112BVFA). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 365 days. Window closes 2025-09-18.  
  **Happened** 2025-02-14, 149 days later: New York City Department of Design and Construction, HH112BVFA: Brownsville Women's Center Fire Alarm and Sprinkler Upgrade. [nyc-crol:20250210024](https://a856-cityrecord.nyc.gov/RequestDetail/20250210024)
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: HH112CTFS | Clarke Thomas Help USA: Fire Alarm Upgrade | phase Design, forecast phase end 2025-03-14 | budget USD 2999495 | sponsor DHS | SHELTERS FOR HOMELESS INDIVIDUALS (HH112CTFS). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 365 days. Window closes 2025-09-18.  
  **Happened** 2025-07-11, 296 days later: New York City Department of Design and Construction, 85025B0073 - HH112CTFS Clarke Thomas Building Fire Alarm & Emergency Lighting Upgrade. [nyc-crol:20250627031](https://a856-cityrecord.nyc.gov/RequestDetail/20250627031)
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: PV143INFR | Elaine Kaufman Center - Infrastructure Phase One | phase Design, forecast phase end 2024-08-02 | budget USD 2577349.59 | sponsor DCLA | ESSENTIAL RECONSTRUCTION OF FACILITIES (PV143INFR). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 365 days. Window closes 2025-09-18.  
  **Happened** 2025-08-08, 324 days later: New York City Department of Design and Construction, 85025B0077 - PV143INFR: Kaufman Music Center  HVAC Renovation. [nyc-crol:20250801030](https://a856-cityrecord.nyc.gov/RequestDetail/20250801030)
- **Saw** 2024-12-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202409: HH112BVFA | Brownsville Women's Center:357 Saratoga Fire Alarm | phase Design, forecast phase end 2025-03-20 | budget USD 4766101 | sponsor DHS | SHELTERS FOR HOMELESS INDIVIDUALS (HH112BVFA). [source](https://web.archive.org/web/20241220103639/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 365 days. Window closes 2025-12-18.  
  **Happened** 2025-02-14, 58 days later: New York City Department of Design and Construction, HH112BVFA: Brownsville Women's Center Fire Alarm and Sprinkler Upgrade. [nyc-crol:20250210024](https://a856-cityrecord.nyc.gov/RequestDetail/20250210024)
- **Saw** 2024-12-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202409: HWCB25KR | Curb Contracts - Brooklyn and Staten Island. | phase Design, forecast phase end 2025-01-04 | budget USD 2760000 | sponsor DOT | SIDEWALK RECONSTRUCTION (HWCB25KR). [source](https://web.archive.org/web/20241220103639/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 365 days. Window closes 2025-12-18.  
  **Happened** 2025-01-03, 16 days later: New York City Department of Design and Construction, 85025B0033 - HWCB25KR: REPLACEMENT OF CONCRETE, STEEL FACED AND GRANITE CURBS AND RELATED SIDEWALK AND ROADWAY RESTORATION. [nyc-crol:20241227028](https://a856-cityrecord.nyc.gov/RequestDetail/20241227028)

Signals with no tender (false alarms): 2024-09-18 New York City Department of Design and Construction (70MULBREC); 2024-09-18 New York City Department of Design and Construction (LQBPEXPN); 2024-12-18 New York City Department of Design and Construction (HWP2021TA).
Tenders with no signal (misses): [nyc-crol:20261116019](https://a856-cityrecord.nyc.gov/RequestDetail/20261116019) 2026-11-20; [nyc-crol:20261026019](https://a856-cityrecord.nyc.gov/RequestDetail/20261026019) 2026-10-30; [nyc-crol:20261026020](https://a856-cityrecord.nyc.gov/RequestDetail/20261026020) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-06 to 2026-11-20; plus lab/corpus_extra/w4us-nyc-crol-ddc.jsonl (362 tenders). Thresholds: lab/bench.py, top of file.
