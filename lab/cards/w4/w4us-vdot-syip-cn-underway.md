# PARTIAL: USA, Virginia: Six-Year Improvement Program line with the construction phase marked "Underway" before the highway construction advertisement

**Idea.** Virginia's six-year transport programme shows, on each project's page, when the construction phase starts; projects marked 'Underway' in a new edition are the ones advertised in the following months.
**Rule.** If an edition of Virginia's Six-Year Improvement Program marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** VDOT Six-Year Improvement Program database, line item pages of edition FY26 FINAL

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (31 of 158 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (19% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-07-26: before 29% (78 of 270), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 576 in the file, 270 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 78 of 270 (95% interval 24% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=270) |
| Baseline 2: matched organisations without the signal | 40% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.49 (95% interval 2.15 to 2.88) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 31 of 158 codes ever seen in a notice |
| Lead time (signal to tender) | median 244.5 days; middle half 109.0 to 290.0; 95% at least 30 days ahead (n=78) |
| Real tenders in scope | 560; caught 76 (14%); missed 484 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: funding of the Underway line: any / money in year 1 / money in year 1 and at least USD 1 million
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 223 | 35% (77) | 13% (75 of 560) | 1.00 |
| balanced | 0.6 | 270 | 29% (78) | 14% (76 of 560) | 1.00 |
| wide | 0.0 | 576 | 20% (113) | 20% (113 of 560) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 270 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 24% to 35% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 31 of 158 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 19% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 244.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-07-26: before 29% (78 of 270), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 158. Tender on or before the signal (and none after): 30. Same procedure as the signal: 0. Share not ahead: 19%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 576. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 158; already in a notice on or before the signal date: 31; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-07-26: before 29% (78 of 270), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-07-26: Virginia Department of Transportation, #SMART22 RTE 501 - CONSTRUCT ROUNDABOUT AT BUS 360 | Primary | Lynchburg District | Halifax County | construction phase schedule: Underway | estimate $9832k, previous $2923k, year 1 $2627k (119167). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1746606)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2026-03-10, 227 days later: Virginia Department of Transportation, SMART SCALE - ROUNDABOUT (Order No A15, Lynchburg District, project 6501-041-796, C501). [vdot-ad:2026-03-10:A15](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0326FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, #BF - SALEM YEAR 3 - CULVERT REHAB CONTRACT (B) | Interstate | Salem District | Carroll County | construction phase schedule: Underway | estimate $3515k, previous $1675k, year 1 $1840k (121000). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1791154)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2025-11-12, 109 days later: Virginia Department of Transportation, CULVERT REHABILITATION (Order No N55, Salem District, project 0077-017-807, D604-D607). [vdot-ad:2025-11-12:N55](https://web.archive.org/web/20260106162734/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1125FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, RTE 460 & ALT ROUTE 220 INTERSECTION IMPROVEMENTS | Primary | Salem District | Roanoke County | construction phase schedule: Underway | estimate $26828k, previous $20319k, year 1 $5178k (120611). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1766391)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2026-05-12, 290 days later: Virginia Department of Transportation, SMART SCALE* - INTERSECTION IMPROVEMENTS (Order No A17, Salem District, project 0460-080-486, C501). [vdot-ad:2026-05-12:A17](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0526FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, #OTHERINT - I-295 - CCTV CAMERAS | Interstate | Richmond District | Richmond District-wide | construction phase schedule: Underway | estimate $2727k, previous $2226k, year 1 $250k (120467). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1766294)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2025-09-09, 45 days later: Virginia Department of Transportation, CCTV CAMERA INSTALLATION (Order No N26, Richmond District, project 0085-964-733, M501). [vdot-ad:2025-09-09:N26](https://web.archive.org/web/20251010235649/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0925FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, #SMART20 LONGHILL ROAD SHARED USE PATH | Urban | Hampton Roads District | James City County | construction phase schedule: Underway | estimate $7305k, previous $5654k, year 1 $412k (115512). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1589957)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program marks the construction phase of project number (UPC) X as Underway and gives it money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2026-06-09, 318 days later: Virginia Department of Transportation, SMART SCALE - SHARED USE PATH (Order No A74, Hampton Roads District, project U000-047-729,B603, C501). [vdot-ad:2026-06-09:A74](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0626FIRST_acc.pdf)

Signals with no tender (false alarms): 2025-07-26 Virginia Department of Transportation (121145); 2025-07-26 Virginia Department of Transportation (119824); 2025-07-26 Virginia Department of Transportation (115555).
Tenders with no signal (misses): [vdot-ad:2026-11-10:177](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:178](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:179](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-10 to 2026-11-10; plus lab/corpus_extra/w4us-vdot-ads.jsonl (1394 tenders). Thresholds: lab/bench.py, top of file.
