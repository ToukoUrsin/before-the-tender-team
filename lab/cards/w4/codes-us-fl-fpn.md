# PARTIAL: Florida: STIP item number in the FDOT letting

**Idea.** Florida lists every funded transport item with a financial project number in its STIP workbook; the FDOT letting quotes the same number.
**Rule.** If the FDOT STIP workbook lists an FDOT-managed item with its first construction funds in a later fiscal year, expect the FDOT letting quoting the same financial project number within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** FDOT STIP statewide project detail workbook (stipdsw.xlsx)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (31 of 292 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-08-23: before 21% (203 of 987), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 987 in the file, 987 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 203 of 987 (95% interval 18% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 40% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 2.50 (95% interval 2.31 to 2.70) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 31 of 292 codes ever seen in a notice |
| Lead time (signal to tender) | median 180.0 days; middle half 88.5 to 258.0; 92% at least 30 days ahead (n=203) |
| Real tenders in scope | 835; caught 206 (25%); missed 629 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 987 | 10% (103) | 12% (104 of 835) | 1.00 |
| balanced | 365 | 987 | 21% (203) | 25% (206 of 835) | n/a |
| wide | 450 | 987 | 26% (260) | 32% (264 of 835) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 987 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 18% to 23% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 31 of 292 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 180.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-08-23: before 21% (203 of 987), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 292. Tender on or before the signal (and none after): 31. Same procedure as the signal: 0. Share not ahead: 11%.
- Hits inside 7 days: 8 (3.9%). Signals dated by an archive copy or an estimate: 987. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 292; already in a notice on or before the signal date: 31; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-08-23: before 21% (203 of 987), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-23: Florida Department of Transportation, RESURFACE SUNCOAST PKWY (SR 589) IN PASCO COUNTY (MP 28.5 TO MP 37.3) (PASCO): RESURFACING (FDOT-FPN-451365-1). [source](https://web.archive.org/web/20250823062131/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx)  
  **Predicted** If the FDOT STIP workbook lists an FDOT-managed item with its first construction funds in a later fiscal year, expect the FDOT letting quoting the same financial project number within 365 days. Window closes 2026-08-23.  
  **Happened** 2026-02-19, 180 days later: Florida Department of Transportation, Contract E8W45, financial project 451365-1-52-01, Pasco County. [fdot:E8W45:451365-1-52-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=08260219&lettingDate=2%2F19%2F2026)
- **Saw** 2025-08-23: Florida Department of Transportation, I-95(SR9) YULEE WEIGH STATION RESURFACING (NASSAU): MCCO WEIGH STATION STATIC/WIM (FDOT-FPN-447916-1). [source](https://web.archive.org/web/20250823062131/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx)  
  **Predicted** If the FDOT STIP workbook lists an FDOT-managed item with its first construction funds in a later fiscal year, expect the FDOT letting quoting the same financial project number within 365 days. Window closes 2026-08-23.  
  **Happened** 2025-11-19, 88 days later: Florida Department of Transportation, Contract E21T6, financial project 447916-1-52-01, Nassau County. [fdot:E21T6:447916-1-52-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=02251119&lettingDate=11%2F19%2F2025)
- **Saw** 2025-08-23: Florida Department of Transportation, SR55(US19)NW MAIN STREET FROM OTTER CREEK TO CHIEFLAND (LEVY): RESURFACING (FDOT-FPN-210428-5). [source](https://web.archive.org/web/20250823062131/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx)  
  **Predicted** If the FDOT STIP workbook lists an FDOT-managed item with its first construction funds in a later fiscal year, expect the FDOT letting quoting the same financial project number within 365 days. Window closes 2026-08-23.  
  **Happened** 2026-05-08, 258 days later: Florida Department of Transportation, Contract T2A50, financial project 210428-5-52-01, Levy County. [fdot:T2A50:210428-5-52-01](https://ftp.fdot.gov/public/file/nnp1hauwrkoxkvrmyng6ag/CO-06-10-26BSN-1.pdf)
- **Saw** 2025-08-23: Florida Department of Transportation, SR-814/ATLANTIC BLVD AT LYONS ROAD (BROWARD): INTERSECTION IMPROVEMENT (FDOT-FPN-447550-1). [source](https://web.archive.org/web/20250823062131/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx)  
  **Predicted** If the FDOT STIP workbook lists an FDOT-managed item with its first construction funds in a later fiscal year, expect the FDOT letting quoting the same financial project number within 365 days. Window closes 2026-08-23.  
  **Happened** 2025-09-24, 32 days later: Florida Department of Transportation, Contract T4741, financial project 447550-1-52-01, Broward County. [fdot:T4741:447550-1-52-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=CT250924&lettingDate=9%2F24%2F2025)
- **Saw** 2025-08-23: Florida Department of Transportation, SR 539 FROM N OF ELLIOT ST TO N OF I-4 (POLK): PAVEMENT ONLY RESURFACE (FLEX) (FDOT-FPN-451470-1). [source](https://web.archive.org/web/20250823062131/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx)  
  **Predicted** If the FDOT STIP workbook lists an FDOT-managed item with its first construction funds in a later fiscal year, expect the FDOT letting quoting the same financial project number within 365 days. Window closes 2026-08-23.  
  **Happened** 2026-07-16, 327 days later: Florida Department of Transportation, Contract E1Y39, financial project 451470-1-52-01, Polk County. [fdot:E1Y39:451470-1-52-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=01260716&lettingDate=7%2F16%2F2026)

Signals with no tender (false alarms): 2025-08-23 Florida Department of Transportation (FDOT-FPN-451737-1); 2025-08-23 Florida Department of Transportation (FDOT-FPN-447340-2); 2025-08-23 Florida Department of Transportation (FDOT-FPN-450626-1).
Tenders with no signal (misses): [fdot:E6Q41-R0:430113-7-72-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=06261119&lettingDate=11%2F19%2F2026) 2026-11-19; [fdot:E6Q43:448240-3-72-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=06261119&lettingDate=11%2F19%2F2026) 2026-11-19; [fdot:E6Q60-R0:451077-3-72-01](https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id=06261119&lettingDate=11%2F19%2F2026) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2024-12-03 to 2026-11-19; plus lab/corpus_extra/w4ca-us-fl-fpn.jsonl (1349 tenders). Thresholds: lab/bench.py, top of file.
