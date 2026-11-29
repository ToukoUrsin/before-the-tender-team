# PROVEN: Indiana: STIP project DES number in the INDOT letting notice

**Idea.** Indiana prints a DES number for every project in its four-year transport programme; the letting notice quotes the same DES number when the job goes to bid.
**Rule.** If the Indiana STIP listing shows a project with construction in a later fiscal year, expect an INDOT Notice to Highway Contractors quoting its DES number within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** INDOT STIP project listings FY2020-2024 and FY2024-2028 (PDF)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1971 in the file, 1971 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 653 of 1971 (95% interval 31% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=1970) |
| Baseline 2: matched organisations without the signal | 46% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.19 (95% interval 2.09 to 2.30) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5 of 1370 codes ever seen in a notice |
| Lead time (signal to tender) | median 497.0 days; middle half 363.0 to 581.0; 100% at least 30 days ahead (n=653) |
| Real tenders in scope | 3039; caught 635 (21%); missed 2404 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1971 | 8.7% (172) | 5.7% (174 of 3039) | 1.00 |
| balanced | 730 | 1971 | 33% (653) | 21% (635 of 3039) | 1.00 |
| wide | 1000 | 1971 | 50% (989) | 32% (962 of 3039) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1971 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 31% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 1370 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 497.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-08-05: before 29% (416 of 1415), after 43% (237 of 556)

## Leakage
- Signals with any linked tender: 1370. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 0.4%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1971. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1370; already in a notice on or before the signal date: 5; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2020-08-05: before 29% (416 of 1415), after 43% (237 of 556). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-08-05: Indiana Department of Transportation, SR 46, Dearborn County: Scour Protection (Ero (INDOT-DES-2000245). [source](https://web.archive.org/web/20200805161511/https://www.in.gov/indot/files/STIP_2020-2024-UpdatedProjectlisting.pdf#page=81)  
  **Predicted** If the Indiana STIP listing shows a project with construction in a later fiscal year, expect an INDOT Notice to Highway Contractors quoting its DES number within 730 days. Window closes 2022-08-05.  
  **Happened** 2021-12-15, 497 days later: Indiana Department of Transportation, B-42893-A SCOUR PROTECTION (EROSION). [indot:B-42893-A:2022-01-12:2478](https://www.in.gov/dot/div/contracts/letting/archive/2022/jan12/20220112-REG-NTC.pdf)
- **Saw** 2020-08-05: Indiana Department of Transportation, SR 25, Cass County: Arch Reconstruction (INDOT-DES-2001014). [source](https://web.archive.org/web/20200805161511/https://www.in.gov/indot/files/STIP_2020-2024-UpdatedProjectlisting.pdf#page=49)  
  **Predicted** If the Indiana STIP listing shows a project with construction in a later fiscal year, expect an INDOT Notice to Highway Contractors quoting its DES number within 730 days. Window closes 2022-08-05.  
  **Happened** 2022-03-09, 581 days later: Indiana Department of Transportation, B-42501-A BRIDGE DECK OVERLAY. [indot:B-42501-A:2022-04-06:2239](https://www.in.gov/dot/div/contracts/letting/archive/2022/apr06/20220406-REG-NTC.pdf)
- **Saw** 2020-08-05: Indiana Department of Transportation, I 469, Allen County: Small Structure (INDOT-DES-2000911). [source](https://web.archive.org/web/20200805161511/https://www.in.gov/indot/files/STIP_2020-2024-UpdatedProjectlisting.pdf#page=8)  
  **Predicted** If the Indiana STIP listing shows a project with construction in a later fiscal year, expect an INDOT Notice to Highway Contractors quoting its DES number within 730 days. Window closes 2022-08-05.  
  **Happened** 2022-06-15, 679 days later: Indiana Department of Transportation, R-43168-A SMALL STRUCTURE PIPE LINING. [indot:R-43168-A:2022-07-13:2099](https://www.in.gov/dot/div/contracts/letting/archive/2022/jul13/20220713-REG-NTC.pdf)
- **Saw** 2024-02-15: Indiana Department of Transportation, US 36, Henry County: Intersection Improvement, Roundabout (INDOT-DES-2000152). [source](https://web.archive.org/web/20240215210539/https://www.in.gov/indot/files/STIP_2024-2028_Inital_Project_Listing.pdf#page=77)  
  **Predicted** If the Indiana STIP listing shows a project with construction in a later fiscal year, expect an INDOT Notice to Highway Contractors quoting its DES number within 730 days. Window closes 2026-02-14.  
  **Happened** 2025-02-12, 363 days later: Indiana Department of Transportation, R-43507-A INTERSECTION IMPROVEMENT, ROUNDABOUT. [indot:R-43507-A:2025-03-12:770](https://www.in.gov/dA/18522987e2/20250312-REG-NTC.pdf?language_id=1)
- **Saw** 2024-02-15: Indiana Department of Transportation, IR 5280, Martin County: Bridge Replacement (INDOT-DES-1902785). [source](https://web.archive.org/web/20240215210539/https://www.in.gov/indot/files/STIP_2024-2028_Inital_Project_Listing.pdf#page=124)  
  **Predicted** If the Indiana STIP listing shows a project with construction in a later fiscal year, expect an INDOT Notice to Highway Contractors quoting its DES number within 730 days. Window closes 2026-02-14.  
  **Happened** 2024-10-22, 250 days later: Indiana Department of Transportation, B-42807-A BRIDGE REPLACEMENT. [indot:B-42807-A:2024-11-14:987](https://www.in.gov/dA/1bc034b311/20241114-SUPP2-NTC.pdf?language_id=1)

Signals with no tender (false alarms): 2020-08-05 Indiana Department of Transportation (INDOT-DES-2000545); 2020-08-05 Indiana Department of Transportation (INDOT-DES-1801028); 2020-08-05 Indiana Department of Transportation (INDOT-DES-1901685).
Tenders with no signal (misses): [indot:R-44968-A:2027-03-10:96](https://www.in.gov/indot/files/20270310-NTC-R-44968-A.pdf) 2026-11-24; [indot:R-42857-A:2026-12-09:100](https://www.in.gov/indot/files/20261209-SUPP3-NTC.pdf) 2026-11-19; [indot:R-44251-A:2026-12-09:101](https://www.in.gov/indot/files/20261209-SUPP2-NTC.pdf) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-11-16 to 2026-11-24; plus lab/corpus_extra/w4ca-us-in-des.jsonl (4134 tenders). Thresholds: lab/bench.py, top of file.
