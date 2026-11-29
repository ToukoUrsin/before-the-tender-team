# PARTIAL: USA, Virginia: Six-Year Improvement Program line whose construction phase newly reads "Underway" before the highway construction advertisement

**Idea.** Each project page of Virginia's six-year transport programme shows when the construction phase starts. When a new edition switches that field from a future fiscal year to 'Underway', the advertisement is due.
**Rule.** If a new edition of Virginia's Six-Year Improvement Program newly marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** VDOT Six-Year Improvement Program database, line item pages of editions FY25 FINAL, FY26 DRAFT, FY26 FINAL, FY27 DRAFT, FY27 FINAL

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (9 of 74 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.96 to 1.04) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-04-26: before 32% (14 of 44), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 283 in the file, 49 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 15 of 49 (95% interval 20% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=49) |
| Baseline 2: matched organisations without the signal | 40% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.96 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.46 (95% interval 1.75 to 3.46) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 9 of 74 codes ever seen in a notice |
| Lead time (signal to tender) | median 200.0 days; middle half 153.5 to 304.0; 100% at least 30 days ahead (n=15) |
| Real tenders in scope | 615; caught 23 (3.7%); missed 592 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: funding of the newly Underway line: any / money in year 1 / money in year 1 and at least USD 1 million
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 39 | 36% (14) | 3.6% (22 of 615) | 1.00 |
| balanced | 0.6 | 49 | 31% (15) | 3.7% (23 of 615) | 1.00 |
| wide | 0.0 | 113 | 19% (21) | 8.1% (50 of 615) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 49 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 20% to 45% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 9 of 74 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.96 to 1.04) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 200.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-26: before 32% (14 of 44), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 74. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 12%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 283. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 74; already in a notice on or before the signal date: 9; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-04-26: before 32% (14 of 44), after 20% (1 of 5); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-26: Virginia Department of Transportation, TRENCH WIDENING - ROUTE 3 (SPOTSYLVANIA) | Primary | Fredericksburg District | Spotsylvania County | construction phase schedule: Underway (previous edition FY25 FINAL: not listed) | estimate $5101k, year 1 $754k (125882). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1911322)  
  **Predicted** If a new edition of Virginia's Six-Year Improvement Program newly marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-04-26.  
  **Happened** 2025-11-12, 200 days later: Virginia Department of Transportation, TRENCH WIDENING (Order No N59, Fredericksburg District, project 0003-088-804,N501). [vdot-ad:2025-11-12:N59](https://web.archive.org/web/20260106162734/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1125FIRST_acc.pdf)
- **Saw** 2025-04-26: Virginia Department of Transportation, #SMART22 CAMP PARKWAY CGT | Primary | Hampton Roads District | Southampton County | construction phase schedule: Underway (previous edition FY25 FINAL: FY2029) | estimate $2349k, year 1 $1099k (119218). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1746714)  
  **Predicted** If a new edition of Virginia's Six-Year Improvement Program newly marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-04-26.  
  **Happened** 2026-02-10, 290 days later: Virginia Department of Transportation, SMART SCALE INTERSECTION IMPROVEMENT (Order No A03, Hampton Roads District, project 0058-087-703,C501). [vdot-ad:2026-02-10:A03](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0226FIRST_acc.pdf)
- **Saw** 2025-04-26: Virginia Department of Transportation, ORANGE MARKET PARK AND RIDE/PARKING LOT IMPROVEMENTS | Primary | Salem District | Roanoke County | construction phase schedule: Underway (previous edition FY25 FINAL: not listed) | estimate $1844k, year 1 $250k (125954). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1746991)  
  **Predicted** If a new edition of Virginia's Six-Year Improvement Program newly marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-04-26.  
  **Happened** 2025-09-09, 136 days later: Virginia Department of Transportation, PARKING LOT IMPROVEMENTS (Order No N19, Salem District, project 0311-080-953, C501). [vdot-ad:2025-09-09:N19](https://web.archive.org/web/20251010235649/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0925FIRST_acc.pdf)
- **Saw** 2025-04-26: Virginia Department of Transportation, #BF - LYNCHBURG YEAR 4 RESTORATIVE BRIDGE MN RIGID OVERLAYS | Primary | Lynchburg District | Campbell County | construction phase schedule: Underway (previous edition FY25 FINAL: FY2027) | estimate $8734k, year 1 $1847k (124151). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1791134)  
  **Predicted** If a new edition of Virginia's Six-Year Improvement Program newly marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-04-26.  
  **Happened** 2026-03-10, 318 days later: Virginia Department of Transportation, BRIDGE MAINTENANCE - RIGID OVERLAY (Order No A14, Lynchburg District, project 0029-015-841, B644-B647, C501). [vdot-ad:2026-03-10:A14](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0326FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, I66 OTB & I495 NB SIGN MODIFICATIONS | Interstate | Northern Virginia District | Northern Virginia District-wide | construction phase schedule: Underway (previous edition FY26 DRAFT: not listed) | estimate $9343k, year 1 $730k (127476). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1939491)  
  **Predicted** If a new edition of Virginia's Six-Year Improvement Program newly marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2025-12-09, 136 days later: Virginia Department of Transportation, SIGN MODIFICATION (Order No N76, Northern Virginia District, project 0066-96A-422, C501). [vdot-ad:2025-12-09:N76](https://web.archive.org/web/20260106131833/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1225FIRST_acc.pdf)

Signals with no tender (false alarms): 2025-04-26 Virginia Department of Transportation (121145); 2025-04-26 Virginia Department of Transportation (125602); 2025-04-26 Virginia Department of Transportation (121014).
Tenders with no signal (misses): [vdot-ad:2026-11-10:177](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:178](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:179](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-10 to 2026-11-10; plus lab/corpus_extra/w4us-vdot-ads.jsonl (1394 tenders). Thresholds: lab/bench.py, top of file.
