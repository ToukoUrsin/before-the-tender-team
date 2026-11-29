# PARTIAL: Texas: STIP project CSJ number, then the TxDOT letting under the same CSJ

**Idea.** Texas prints every federally funded road project in the STIP with its control-section-job number (CSJ); TxDOT lets the construction contract under the same CSJ.
**Rule.** If the Texas STIP prints a construction project with its CSJ, expect a TxDOT letting under that CSJ within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Texas STIP highway project listings FY2023-2026 and FY2025-2028 (PDF)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (32 of 141 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (23% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 424 in the file, 424 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 87 of 424 (95% interval 17% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=424) |
| Baseline 2: matched organisations without the signal | 34% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.95 (95% interval 2.58 to 3.36) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 32 of 141 codes ever seen in a notice |
| Lead time (signal to tender) | median 206.0 days; middle half 151.0 to 274.0; 95% at least 30 days ahead (n=87) |
| Real tenders in scope | 16528; caught 87 (0.5%); missed 16441 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 424 | 8.2% (35) | 0.2% (35 of 16528) | 1.00 |
| balanced | 365 | 424 | 21% (87) | 0.5% (87 of 16528) | 1.00 |
| wide | 730 | 65 | 55% (36) | 0.6% (100 of 16528) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 424 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 17% to 25% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 32 of 141 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 23% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 206.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-16: before 35% (23 of 65), after 18% (64 of 359)

## Leakage
- Signals with any linked tender: 141. Tender on or before the signal (and none after): 32. Same procedure as the signal: 0. Share not ahead: 23%.
- Hits inside 7 days: 2 (2.3%). Signals dated by an archive copy or an estimate: 359. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 141; already in a notice on or before the signal date: 32; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-12-16: before 35% (23 of 65), after 18% (64 of 359). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-16: Texas Department of Transportation, YOAKUM, VICTORIA County, US 59: (sponsor TxDOT) (TXDOT-CSJ-0088-05-096). [source](https://ftp.txdot.gov/pub/txdot/tpp/stip/2023-2026/highway-projects.pdf#page=4292)  
  **Predicted** If the Texas STIP prints a construction project with its CSJ, expect a TxDOT letting under that CSJ within 365 days. Window closes 2023-12-16.  
  **Happened** 2023-07-10, 206 days later: Texas Department of Transportation, 0088-05-096 ADD 2 LANES FOR A 4-LANE DIVIDED HIGHWAY (FUTURE I-69 CORRIDOR). [txdot:0088-05-096:2023-08-02](https://data.texas.gov/resource/q3c4-6382.json?control_section_job_csj=0088-05-096)
- **Saw** 2022-12-16: Texas Department of Transportation, YOAKUM, COLORADO County, IH 10: ADD 2 LANES TO CONVERT A 4-LANE TO 6-LANE DIVIDED FACILITY (sponsor ) (TXDOT-CSJ-0271-01-080). [source](https://ftp.txdot.gov/pub/txdot/tpp/stip/2023-2026/highway-projects.pdf#page=937)  
  **Predicted** If the Texas STIP prints a construction project with its CSJ, expect a TxDOT letting under that CSJ within 365 days. Window closes 2023-12-16.  
  **Happened** 2023-05-16, 151 days later: Texas Department of Transportation, 0271-01-080 ADD LANES FOR 6-LANE FACILITY. [txdot:0271-01-080:2023-06-28](https://data.texas.gov/resource/q3c4-6382.json?control_section_job_csj=0271-01-080)
- **Saw** 2025-10-09: Texas Department of Transportation, DALLAS, Various County, VA: TRACK, MONITOR, AND ASSESS REGIONAL TRANSPORTATION AND AIR QUALITY PROJECTS THRO (sponsor NCTCOG) (TXDOT-CSJ-0918-00-484). [source](https://web.archive.org/web/20251009010802/https://www.txdot.gov/content/dam/docs/division/tpp/stip/appendix-f-highway-projects.pdf#page=343)  
  **Predicted** If the Texas STIP prints a construction project with its CSJ, expect a TxDOT letting under that CSJ within 365 days. Window closes 2026-10-09.  
  **Happened** 2026-07-06, 270 days later: Texas Department of Transportation, 0918-00-484 Projects through the RAPTS website; incudes software development and NCTCOG Staff Time. [txdot:0918-00-484:2026-08-18](https://data.texas.gov/resource/xmzg-npd9.json?control_section_job_csj=0918-00-484)
- **Saw** 2025-10-09: Texas Department of Transportation, DALLAS, ROCKWALL County, FM 549: WIDEN FROM 2 LANE RURAL TO 4 LANE URBAN (sponsor TXDOT-DALLAS) (TXDOT-CSJ-1015-01-024). [source](https://web.archive.org/web/20251009010802/https://www.txdot.gov/content/dam/docs/division/tpp/stip/appendix-f-highway-projects.pdf#page=369)  
  **Predicted** If the Texas STIP prints a construction project with its CSJ, expect a TxDOT letting under that CSJ within 365 days. Window closes 2026-10-09.  
  **Happened** 2025-12-23, 75 days later: Texas Department of Transportation, 1015-01-024 RECONSTRUCT AND WIDEN 2 LANE TO 4 LANE ROADWAY WITH NEW SHARED USE PATH AND INTERSECTION IMPROVEMENTS. [txdot:1015-01-024:2026-02-04](https://data.texas.gov/resource/xmzg-npd9.json?control_section_job_csj=1015-01-024)
- **Saw** 2025-10-09: Texas Department of Transportation, FORT WORTH, TARRANT County, CS: REHABILITATE 6 TO 6 LANE ROADWAY (MILL AND OVERLAY) AND CONSTRUCT PEDESTRIAN IMP (sponsor FORT WORTH) (TXDOT-CSJ-0902-90-344). [source](https://web.archive.org/web/20251009010802/https://www.txdot.gov/content/dam/docs/division/tpp/stip/appendix-f-highway-projects.pdf#page=334)  
  **Predicted** If the Texas STIP prints a construction project with its CSJ, expect a TxDOT letting under that CSJ within 365 days. Window closes 2026-10-09.  
  **Happened** 2026-08-26, 321 days later: Texas Department of Transportation, 0902-90-344 REHABILITATE 6 TO 6 LANE ROADWAY (MILL AND OVERLAY) AND CONSTRUCT PEDESTRIAN IMPROVEMENTS INCLUDING NEW AND WIDENED SIDEWALKS, CROSSWALKS, WAYFINDING SIGNAGE, AND TRAFFIC SIGNALS. [txdot:0902-90-344:2026-10-08](https://data.texas.gov/resource/drau-zphx.json?control_section_job_csj=0902-90-344)

Signals with no tender (false alarms): 2022-12-16 Texas Department of Transportation (TXDOT-CSJ-0425-02-037); 2025-10-09 Texas Department of Transportation (TXDOT-CSJ-0914-33-076); 2025-10-09 Texas Department of Transportation (TXDOT-CSJ-0918-24-286).
Tenders with no signal (misses): [txdot:0342-04-037:2026-11-24](https://data.texas.gov/resource/drau-zphx.json?control_section_job_csj=0342-04-037) 2026-10-12; [txdot:6509-54-001:2026-11-24](https://data.texas.gov/resource/drau-zphx.json?control_section_job_csj=6509-54-001) 2026-10-12; [txdot:6511-88-001:2026-11-23](https://data.texas.gov/resource/drau-zphx.json?control_section_job_csj=6511-88-001) 2026-10-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-07-20 to 2026-10-12; plus lab/corpus_extra/w4ca-us-tx-csj.jsonl (18702 tenders). Thresholds: lab/bench.py, top of file.
