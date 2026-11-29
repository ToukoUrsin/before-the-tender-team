# DEAD: USA, Virginia: Six-Year Improvement Program line (project number UPC) before the highway construction advertisement

**Idea.** Each spring Virginia's transport department publishes its six-year programme with a project number (UPC) for every funded project; when the works are advertised the notice prints the same UPC.
**Rule.** If an edition of Virginia's Six-Year Improvement Program lists project number (UPC) X with money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** VDOT Six-Year Improvement Program database (syip.virginiadot.org), editions FY26 DRAFT, FY26 FINAL, FY27 DRAFT, FY27 FINAL

**Verdict: DEAD.** not ahead of the tender: 73% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 18043 in the file, 3001 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.7%: 200 of 3001 (95% interval 5.8% to 7.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=2901) |
| Baseline 2: matched organisations without the signal | 40% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.50 (95% interval 2.39 to 2.61) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1579 of 2114 codes ever seen in a notice |
| Lead time (signal to tender) | median 200.0 days; middle half 109.0 to 290.0; 94% at least 30 days ahead (n=200) |
| Real tenders in scope | 615; caught 160 (26%); missed 455 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how firmly the line is funded: any line / money in year 1 / money in year 1, fully funded and at least USD 1 million
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 1353 | 11% (151) | 19% (114 of 615) | 1.00 |
| balanced | 0.5 | 3001 | 6.7% (200) | 26% (160 of 615) | 1.00 |
| wide | 0.0 | 9328 | 3.4% (319) | 40% (249 of 615) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3001 scoreable signals (need 30)
- FAIL **hit rate**: 6.7%, 95% interval 5.8% to 7.6% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1579 of 2114 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 73% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 200.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-26: before 5.8% (85 of 1457), after 7.4% (115 of 1544)

## Leakage
- Signals with any linked tender: 2114. Tender on or before the signal (and none after): 1535. Same procedure as the signal: 0. Share not ahead: 73%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 18043. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2114; already in a notice on or before the signal date: 1579; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-04-26: before 5.8% (85 of 1457), after 7.4% (115 of 1544). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-26: Virginia Department of Transportation, TWO-LANE RURAL ROADS RUMBLE STRIP IMPROV CONTRACT 3 | Secondary | Bristol District | Bristol District-wide | estimate $6910k, previous $460k, year 1 $4200k, years 2-6 $2250k (124830). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1905670)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program lists project number (UPC) X with money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-04-26.  
  **Happened** 2025-11-12, 200 days later: Virginia Department of Transportation, PAVEMENT MARKING AND RUMBLE STRIP INSTALLATION (Order No N56, Bristol District, project 9999-961-847, N501). [vdot-ad:2025-11-12:N56](https://web.archive.org/web/20260106162734/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1125FIRST_acc.pdf)
- **Saw** 2025-04-26: Virginia Department of Transportation, RTE 3 CLEAR ZONE IMPR - MEDIAN IMPRMTS | Primary | Fredericksburg District | Spotsylvania County | estimate $2182k, previous $373k, year 1 $1809k, years 2-6 $0k (122820). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1847603)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program lists project number (UPC) X with money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-04-26.  
  **Happened** 2025-06-10, 45 days later: Virginia Department of Transportation, MEDIAN IMPROVEMENTS (Order No L58, Fredericksburg District, project 0003-088-779, N501). [vdot-ad:2025-06-10:L58](https://web.archive.org/web/20251010235727/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0625FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, TWO-LANE RURAL ROADS RUMBLE STRIP IMPROV CONTRACT 3 | Secondary | Bristol District | Bristol District-wide | estimate $7697k, previous $460k, year 1 $4200k, years 2-6 $3037k (124830). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1905670)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program lists project number (UPC) X with money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2025-11-12, 109 days later: Virginia Department of Transportation, PAVEMENT MARKING AND RUMBLE STRIP INSTALLATION (Order No N56, Bristol District, project 9999-961-847, N501). [vdot-ad:2025-11-12:N56](https://web.archive.org/web/20260106162734/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1125FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, #SMART24 BUS 29-INTERSECTION IMPROVEMENTS AT RTE 163 | Primary | Lynchburg District | Amherst County | estimate $2077k, previous $508k, year 1 $500k, years 2-6 $1952k (123201). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1853875)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program lists project number (UPC) X with money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2026-05-12, 290 days later: Virginia Department of Transportation, SMART SCALE - ROADWAY IMPROVEMENTS (Order No A48, Lynchburg District, project 0766-005-765,C501). [vdot-ad:2026-05-12:A48](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0526FIRST_acc.pdf)
- **Saw** 2025-07-26: Virginia Department of Transportation, #SMART22-US ROUTE 1- AUGUSTINE AVENUE INTERSECTION | Primary | Fredericksburg District | Fredericksburg | estimate $4458k, previous $2973k, year 1 $1000k, years 2-6 $485k (119114). [source](https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1746594)  
  **Predicted** If an edition of Virginia's Six-Year Improvement Program lists project number (UPC) X with money in the first programme year, expect a Virginia Department of Transportation Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-07-26.  
  **Happened** 2026-06-09, 318 days later: Virginia Department of Transportation, SMART SCALE - INTERSECTION IMPROVEMETS (Order No A86, Fredericksburg District, project 0001-111-342,C501). [vdot-ad:2026-06-09:A86](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0626FIRST_acc.pdf)

Signals with no tender (false alarms): 2025-04-26 Virginia Department of Transportation (125214); 2025-04-26 Virginia Department of Transportation (121538); 2025-07-26 Virginia Department of Transportation (115244).
Tenders with no signal (misses): [vdot-ad:2026-11-10:177](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:178](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:179](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-10 to 2026-11-10; plus lab/corpus_extra/w4us-vdot-ads.jsonl (1394 tenders). Thresholds: lab/bench.py, top of file.
