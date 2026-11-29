# PARTIAL: USA, New York City: capital project in the Design phase on the Capital Projects Dashboard before the City Record solicitation quoting its project ID (730-day window)

**Idea.** Three times a year the city publishes the Capital Projects Dashboard data: every capital project with its ID, managing agency, current phase and forecast phase end. The Department of Design and Construction prints the same project ID in the title of its City Record solicitations. Variant: the same events scored with a 730-day window; only the first edition (dated 2024-09-18) has a closed window.
**Rule.** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** NYC Open Data, "Capital Projects Dashboard - Citywide Budget and Schedule" (fb86-vt7u)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 8.2% to 16% (lower end must reach 10%)); fails: the code is not in tenders before the signal (83 of 169 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (47% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2024-09-18: before 12% (27 of 231), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 1204 in the file, 231 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 27 of 231 (95% interval 8.2% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=231) |
| Baseline 2: matched organisations without the signal | 40% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.49 (95% interval 2.13 to 2.92) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 83 of 169 codes ever seen in a notice |
| Lead time (signal to tender) | median 485.0 days; middle half 366.0 to 541.0; 100% at least 30 days ahead (n=27) |
| Real tenders in scope | 167; caught 45 (27%); missed 122 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: phase: Design or Construction Procurement / Design / Design with forecast phase end within 180 days
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 146 | 16% (23) | 26% (44 of 167) | 1.00 |
| balanced | 0.6 | 231 | 12% (27) | 27% (45 of 167) | 1.00 |
| wide | 0.0 | 325 | 8.6% (28) | 29% (48 of 167) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 231 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 8.2% to 16% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 83 of 169 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 47% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 485.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-18: before 12% (27 of 231), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 169. Tender on or before the signal (and none after): 80. Same procedure as the signal: 0. Share not ahead: 47%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 288. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 169; already in a notice on or before the signal date: 83; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-09-18: before 12% (27 of 231), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: PV957DGRW | DeGraw Firehouse Renovation | phase Design, forecast phase end 2025-01-20 | budget USD 13600000 | sponsor DCLA | ESSENTIAL RECONSTRUCTION OF FACILITIES (PV957DGRW). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 730 days. Window closes 2026-09-18.  
  **Happened** 2026-01-16, 485 days later: New York City Department of Design and Construction, PV957DGRW Degraw Firehouse Renovation. [nyc-crol:20260114020](https://a856-cityrecord.nyc.gov/RequestDetail/20260114020)
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: PV143INFR | Elaine Kaufman Center - Infrastructure Phase One | phase Design, forecast phase end 2024-08-02 | budget USD 2577349.59 | sponsor DCLA | ESSENTIAL RECONSTRUCTION OF FACILITIES (PV143INFR). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 730 days. Window closes 2026-09-18.  
  **Happened** 2025-08-08, 324 days later: New York City Department of Design and Construction, 85025B0077 - PV143INFR: Kaufman Music Center  HVAC Renovation. [nyc-crol:20250801030](https://a856-cityrecord.nyc.gov/RequestDetail/20250801030)
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: HWP21KRC | Installation of pedestrian ramps at 44 non-standard corners in Brooklyn and Staten Island. | phase Design, forecast phase end 2025-07-01 | budget USD 8177306 | sponsor DOT | PEDESTRIAN RAMP CONSTRUCTION (HWP21KRC). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 730 days. Window closes 2026-09-18.  
  **Happened** 2026-03-06, 534 days later: New York City Department of Design and Construction, HWP21KRC - NON-STANDARD PEDESTRIAN RAMP INSTALLATIONS, BROOKLYN & STATEN ISLAND. [nyc-crol:20260227025](https://a856-cityrecord.nyc.gov/RequestDetail/20260227025)
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: HWP2020TA | Complex Ped Ramp Installs-Manh, Brnx,Bk, & Queens | phase Design, forecast phase end 2024-07-31 | budget USD 28786871 | sponsor DOT | PRIMARY STREET RECONSTRUCTION (HWP2020TA). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 730 days. Window closes 2026-09-18.  
  **Happened** 2025-01-10, 114 days later: New York City Department of Design and Construction, 85025B0036 - HWP2020TA- INSTALLATION OF NON-STANDARD PEDESTRIAN RAMPS. [nyc-crol:20250106044](https://a856-cityrecord.nyc.gov/RequestDetail/20250106044)
- **Saw** 2024-09-18: New York City Department of Design and Construction, Capital Projects Dashboard, reporting period 202405: PV291-QM2 | Queens Museum of Art- Phase 2 Expansion | phase Design, forecast phase end 2024-09-30 | budget USD 38362841.67 | sponsor DCLA | ESSENTIAL RECONSTRUCTION OF FACILITIES (PV291-QM2). [source](https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD)  
  **Predicted** If the Capital Projects Dashboard shows a Department of Design and Construction project in the Design phase, expect a City Record solicitation quoting the same project ID within 730 days. Window closes 2026-09-18.  
  **Happened** 2026-04-24, 583 days later: New York City Department of Design and Construction, PV291-QM2 - Queens Museum Expansion Phase 2. [nyc-crol:20260420020](https://a856-cityrecord.nyc.gov/RequestDetail/20260420020)

Signals with no tender (false alarms): 2024-09-18 New York City Department of Design and Construction (70MULBREC); 2024-09-18 New York City Department of Design and Construction (HWP21KQC); 2024-09-18 New York City Department of Design and Construction (LQD122-WN).
Tenders with no signal (misses): [nyc-crol:20261116019](https://a856-cityrecord.nyc.gov/RequestDetail/20261116019) 2026-11-20; [nyc-crol:20261026019](https://a856-cityrecord.nyc.gov/RequestDetail/20261026019) 2026-10-30; [nyc-crol:20261026020](https://a856-cityrecord.nyc.gov/RequestDetail/20261026020) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-06 to 2026-11-20; plus lab/corpus_extra/w4us-nyc-crol-ddc.jsonl (362 tenders). Thresholds: lab/bench.py, top of file.
