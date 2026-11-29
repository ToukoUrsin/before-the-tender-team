# PARTIAL: United States (Texas): state building-work registration of USD 500,000 or more by a public academic or state health buyer, then its tender

**Idea.** In Texas every building job of USD 50,000 or more must be registered with the state licensing department before work starts; the public register names the room, the cost and the start date, and public hospitals and health campuses then tender the work on the state bid board.
**Rule.** If a Texas public academic or state health buyer registers a building job of USD 500,000 or more in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Department of Licensing and Regulation, TABS project register (public search)

**Verdict: PARTIAL.** fails: hit rate (8.0%, 95% interval 5.1% to 12% (lower end must reach 10%))

| | |
|---|---|
| Signals | 371 in the file, 239 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.0%: 19 of 239 (95% interval 5.1% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.5% (organisation level; after the signal: 8.0%; n=239) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 5.5% |
| Lift over random days | 2.96 (95% interval 1.25 to 7.03) |
| Lift over matched organisations | 39.00 (95% interval 2.37 to 642.28) |
| Lead time (signal to tender) | median 70.0 days; middle half 45.0 to 119.0; 84% at least 30 days ahead (n=19) |
| Real tenders in scope | 3391; caught 19 (0.6%); missed 3372 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 269 | 6.7% (18) | 0.5% (18 of 3391) | 7.90 |
| balanced | 365 | 239 | 8.0% (19) | 0.6% (19 of 3391) | 2.96 |
| wide | 540 | 205 | 8.3% (17) | 0.6% (19 of 3391) | 3.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 239 scoreable signals (need 30)
- FAIL **hit rate**: 8.0%, 95% interval 5.1% to 12% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.96 (95% interval 1.25 to 7.03) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 39.00 (95% interval 2.37 to 642.28) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-27: before 5.4% (9 of 167), after 14% (10 of 72)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-27: before 5.4% (9 of 167), after 14% (10 of 72). Holds.

## Organisations
- 10 organisations in the signals, 10 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-22: Ut Health Center At Tyler, Biomedical Research Facility - B Wing | University of Texas Health Science Center at Tyler Biomedical Research Building | $2,400,000 | Renovation/Alteration | Renovation of existing level 1 lab spaces and the adjoining corridor space. (TABS2024001549). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024001549)  
  **Predicted** If a Texas public academic or state health buyer registers a building job of USD 500,000 or more in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2024-09-21.  
  **Happened** 2023-11-06, 45 days later: Ut Health Center At Tyler, Biomedical Research 'B' Wing Renovations-Phase 1. [esbd:UTHSCT2024-0001](https://www.txsmartbuy.gov/esbd/UTHSCT2024-0001)
- **Saw** 2025-04-09: Health & Human Services Commission, KSH MSU Fencing & Courtyard Improvements | Kerrville State Hospital | $630,000 | Renovation/Alteration | Patient courtyard improvements including additional fencing, a 924 sq. ft. concrete pad to relocate exterior exercise equipment, and a shade structure. Also, ad (TABS2025016287). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025016287)  
  **Predicted** If a Texas public academic or state health buyer registers a building job of USD 500,000 or more in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2026-04-09.  
  **Happened** 2025-06-18, 70 days later: Health & Human Services Commission, Project 25-001-KSH - Maximum Security Unit Fencing & Courtyard Improvements at Kerrville State Hospital. [esbd:HHS0016170](https://www.txsmartbuy.gov/esbd/HHS0016170)
- **Saw** 2025-05-05: Texas Tech Health Science Cnt, TTUHSC+Midland PA CCAP Expansion (BLDG C) | PA Expansion Building (BLDG C) and B60 (BLDG B - Dorothy and Todd Aaron Med. Science Bldg) | $10,000,000 | New Construction | 13,396 sf, one-story new Building (BLDG C) and 2,694 Renovation of Room B60 in the Dorothy and Todd Aaron Medical Science Building (TABS2025018128). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025018128)  
  **Predicted** If a Texas public academic or state health buyer registers a building job of USD 500,000 or more in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2026-05-05.  
  **Happened** 2025-05-27, 22 days later: Texas Tech University / System, 22-10 TTUHSC Midland PA New Addition - CSP RFP. [esbd:22-10_TTUHSC-Midland-PA_CSP-RFP](https://www.txsmartbuy.gov/esbd/22-10_TTUHSC-Midland-PA_CSP-RFP)
- **Saw** 2025-05-07: UT Southwestern Medical Center Dallas, WA1.722 UTSW MRI Replacement | Outpatient Building | $1,400,000 | Renovation/Alteration | 3T MRI Replacement in Medical Office Building (TABS2025018500). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025018500)  
  **Predicted** If a Texas public academic or state health buyer registers a building job of USD 500,000 or more in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-09-02, 118 days later: UT Southwestern Medical Center Dallas, WA1.722 3T MRI Replacement. [esbd:FY2025-RFP-HC-00175](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00175)
- **Saw** 2025-11-05: Health & Human Services Commission, New HVAC Units at Buildings 506,523, and 524 Project No. 25-102-LFL | Lufkin State Supported Living Center | $750,000 | Renovation/Alteration | The Project consists of the renovation of the existing Building 506, Building 523 and Building 524 to replace the existing HVAC units for the buildings. The (TABS2026005136). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2026005136)  
  **Predicted** If a Texas public academic or state health buyer registers a building job of USD 500,000 or more in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2026-11-05.  
  **Happened** 2026-03-25, 140 days later: Health & Human Services Commission, Project 25-102-LFL HVAC Unit Replacements at Lufkin SSLC. [esbd:HHS0016973v2](https://www.txsmartbuy.gov/esbd/HHS0016973v2)

Signals with no tender (false alarms): 2022-09-08 UT Southwestern Medical Center Dallas (TABS2023000485); 2023-08-31 UT Medical Branch (Galveston) (TABS2023027224); 2024-09-13 UT Health/Science Center-San Antonio (TABS2025000974).
Tenders with no signal (misses): [esbd:HHS0018231](https://www.txsmartbuy.gov/esbd/HHS0018231) 2026-11-25; [esbd:HHS0018192](https://www.txsmartbuy.gov/esbd/HHS0018192) 2026-11-23; [esbd:HHS0018233](https://www.txsmartbuy.gov/esbd/HHS0018233) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-25; plus lab/corpus_extra/w4us-tx-esbd-health-pool.jsonl (3391 tenders). Thresholds: lab/bench.py, top of file.
