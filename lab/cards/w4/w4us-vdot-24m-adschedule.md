# PROVEN: USA, Virginia: 24-month construction advertisement schedule (UPC and target month) before the Notice of Advertisement

**Idea.** Virginia's transport department posts a spreadsheet of every construction contract it plans to advertise in the next 24 months, with the project number (UPC) and a target month; the advertisement later prints the same UPC.
**Rule.** If VDOT's 24-month advertisement schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** VDOT 24-Month Advertisement Schedule (Excel on the Advertisements page)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 563 in the file, 253 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 190 of 253 (95% interval 69% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=253) |
| Baseline 2: matched organisations without the signal | 40% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.49 (95% interval 2.14 to 2.90) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 22 of 267 codes ever seen in a notice |
| Lead time (signal to tender) | median 151.0 days; middle half 60.0 to 217.0; 89% at least 30 days ahead (n=190) |
| Real tenders in scope | 674; caught 163 (24%); missed 511 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how near the target advertisement date is: any row / within 12 months / within 6 months
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 148 | 80% (118) | 17% (114 of 674) | 1.00 |
| balanced | 0.6 | 253 | 75% (190) | 24% (163 of 674) | 1.00 |
| wide | 0.0 | 409 | 50% (206) | 26% (172 of 674) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 253 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 69% to 80% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 22 of 267 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-06: before 57% (51 of 90), after 85% (139 of 163)

## Leakage
- Signals with any linked tender: 267. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 6.7%.
- Hits inside 7 days: 15 (7.9%). Signals dated by an archive copy or an estimate: 409. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 267; already in a notice on or before the signal date: 22; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-03-06: before 57% (51 of 90), after 85% (139 of 163). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-03: Virginia Department of Transportation, RTE 354 OVER DEEP RUN CULVERT REPLACE ID 30563 | target advertisement 2025-02-25 | construction estimate USD 2273426.0 | state project 0354-051-596,D601, M501, P101, R201 (123071). [source](https://web.archive.org/web/20250203180736/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthAdSched_acc.xlsx)  
  **Predicted** If VDOT's 24-month advertisement schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-02-03.  
  **Happened** 2025-02-11, 8 days later: Virginia Department of Transportation, CULVERT REPLACEMENT (Order No M41, Fredericksburg District, project 0354-051-596, D601, M501). [vdot-ad:2025-02-11:M41](https://web.archive.org/web/20250307084916/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0225FIRST_acc.pdf)
- **Saw** 2025-03-06: Virginia Department of Transportation, #SGR21VB ROUTE 640 BRIDGE AND APPROACHES | target advertisement 2025-08-26 | construction estimate USD 4024074.0 | state project 0640-045-744,B619, M501, P101, R201 (117021). [source](https://web.archive.org/web/20250306052150/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthAdSched_acc.xlsx)  
  **Predicted** If VDOT's 24-month advertisement schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-03-06.  
  **Happened** 2025-12-09, 278 days later: Virginia Department of Transportation, SGR- BRIDGE REPLACEMENT (Order No N80, Staunton District, project 0640-045-744, B619, M501). [vdot-ad:2025-12-09:N80](https://web.archive.org/web/20260106131833/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1225FIRST_acc.pdf)
- **Saw** 2025-10-10: Virginia Department of Transportation, #BF - SALEM YEAR 3 - CULVERT REHAB CONTRACT (A) | target advertisement 2025-11-15 | construction estimate USD 3686350.0 | state project BR02-962-806 (120999). [source](https://web.archive.org/web/20251010235804/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthADSched_acc.xlsx)  
  **Predicted** If VDOT's 24-month advertisement schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-03-10, 151 days later: Virginia Department of Transportation, CULVERT REHABILITATION (Order No N54, Salem District, project BR02-962-806, D601-D603,). [vdot-ad:2026-03-10:N54](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0326FIRST_acc.pdf)
- **Saw** 2025-10-10: Virginia Department of Transportation, #BF - RTE 612 OVER APPLEWHITE SWAMP REPLACEME.(FED ID 17780) | target advertisement 2025-12-15 | construction estimate USD 2550015.0 | state project 0612-087-715 (122528). [source](https://web.archive.org/web/20251010235804/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthADSched_acc.xlsx)  
  **Predicted** If VDOT's 24-month advertisement schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-10-10.  
  **Happened** 2025-12-09, 60 days later: Virginia Department of Transportation, CULVERT REPLACEMENT (Order No N74, Hampton Roads District, project 0612-087-715,D662,N501). [vdot-ad:2025-12-09:N74](https://web.archive.org/web/20260106131833/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1225FIRST_acc.pdf)
- **Saw** 2025-10-10: Virginia Department of Transportation, #SMART22 RTE 460 INTERSECTIONS-W. RURITAN RD TO HUNTRIDGE RD | target advertisement 2026-07-15 | construction estimate USD 12451290.0 | state project 0460-080-973 (122110). [source](https://web.archive.org/web/20251010235804/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthADSched_acc.xlsx)  
  **Predicted** If VDOT's 24-month advertisement schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-05-12, 214 days later: Virginia Department of Transportation, SMART SCALE* - INTERSECTION IMPROVEMENTS (Order No A17, Salem District, project 0460-080-486, C501). [vdot-ad:2026-05-12:A17](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0526FIRST_acc.pdf)

Signals with no tender (false alarms): 2025-02-03 Virginia Department of Transportation (117018); 2025-03-06 Virginia Department of Transportation (121681); 2025-10-10 Virginia Department of Transportation (123844).
Tenders with no signal (misses): [vdot-ad:2026-11-10:177](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:178](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10; [vdot-ad:2026-11-10:179](https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/1126FIRST_acc.pdf) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-10 to 2026-11-10; plus lab/corpus_extra/w4us-vdot-ads.jsonl (1394 tenders). Thresholds: lab/bench.py, top of file.
