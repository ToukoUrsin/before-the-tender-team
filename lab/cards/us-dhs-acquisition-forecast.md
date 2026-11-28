# PARTIAL: United States: Department of Homeland Security acquisition forecast records

**Idea.** A US department publishes a forecast record for each planned contract with an estimated solicitation date; the SAM.gov notice later quotes the forecast number.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: hit rate (0.4%, 95% interval 0.2% to 0.6% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6479 in the file, 4570 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.4%: 17 of 4570 (95% interval 0.2% to 0.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 17 codes ever seen in a notice |
| Lead time (signal to tender) | median 115.0 days; middle half 50.0 to 192.0; 76% at least 30 days ahead (n=17) |
| Real tenders in scope | 565; caught 54 (9.6%); missed 511 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5852 | 0.2% (12) | 4.2% (24 of 565) | n/a |
| balanced | 540 | 4570 | 0.4% (17) | 9.6% (54 of 565) | n/a |
| wide | 900 | 3064 | 0.4% (13) | 9.9% (56 of 565) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 4570 scoreable signals (need 30)
- FAIL **hit rate**: 0.4%, 95% interval 0.2% to 0.6% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-08: before 0.4% (13 of 3202), after 0.3% (4 of 1368)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 17; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-07-08: before 0.4% (13 of 3202), after 0.3% (4 of 1368). Holds.

## Organisations
- 95 organisations in the signals, 49 found as buyers in the corpus (27 exact name, 20 by name inside name, 2 by key words, 0 by national id); 46 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-14: Department of Homeland Security, DHS HQ/CISA, Sector Risk Management | NAICS 541611 - Administrative Management and General Management Consulting Services | first archived copy 20230904210341 (F2023062861). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2025-02-04.  
  **Happened** 2023-12-07, 115 days later: OFFICE OF PROCUREMENT OPERATIONS, SECTOR RISK MANAGEMENT AGENCY OPERATIONS & ANALYSIS. [SAM-2e94e70874944a03b5280091d8a74131](https://sam.gov/opp/2e94e70874944a03b5280091d8a74131/view)
- **Saw** 2023-09-05: Department of Homeland Security, USCG/CG-912, Program management and technical support services to develop capabilities-related products per Joint Requirements Integration and Management System | NAICS 541611 - Administrative Management and General Management Consulting Services | first archived copy 20240530010339 (F2023062823). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2025-02-26.  
  **Happened** 2024-03-15, 192 days later: US COAST GUARD, Joint Requirements Integration and Management System (JRIMS) Capabilities Documents for the United States Coast Guard. [SAM-2c9617722d914bcb8a564d82493ba07d](https://sam.gov/opp/2c9617722d914bcb8a564d82493ba07d/view)
- **Saw** 2024-05-22: Department of Homeland Security, USCG/CG-912, USCG Academy Athletic Bus Contract | NAICS 485510 - Charter Bus Industry | first archived copy 20240530010339 (F2024066351). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2025-11-13.  
  **Happened** 2025-01-24, 247 days later: US COAST GUARD, BUS TRANSPORTATION SERVICES. [SAM-ed528e60eb664bf7b0cbabf49b81169d](https://sam.gov/opp/ed528e60eb664bf7b0cbabf49b81169d/view)
- **Saw** 2024-07-15: Department of Homeland Security, USCG/CG-912, Engineering and Technical Support Services to support MSC vessel design review | NAICS 541330 - Engineering Services | first archived copy 20240726154739 (F2024066878). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2026-01-06.  
  **Happened** 2024-07-23, 8 days later: US COAST GUARD, Engineering and Technical Support Services to support MSC vessel design review. [SAM-ed3dec50ec0f45449fbe6fc89bc759e2](https://sam.gov/opp/ed3dec50ec0f45449fbe6fc89bc759e2/view)
- **Saw** 2024-12-18: Department of Homeland Security, USCG/CG-912, CAPI Ship Management Support Services | NAICS 488330 - Navigational Services to Shipping | first archived copy 20250407154318 (F2025068999). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2026-06-11.  
  **Happened** 2025-02-06, 50 days later: US COAST GUARD, Notice of Intent to Sole Source: Ship Management and Training Support Services. [SAM-682640227e3348989ccbf7a008746b79](https://sam.gov/opp/682640227e3348989ccbf7a008746b79/view)

Signals with no tender (false alarms): 2021-06-16 Department of Homeland Security, USCG/SFLC (F2021054791); 2023-07-24 Department of Homeland Security, USSS (F2023062258); 2024-06-06 Department of Homeland Security, DHS HQ/S&T (F2024066527).
Tenders with no signal (misses): [ted:822919-2026](https://ted.europa.eu/en/notice/-/detail/822919-2026) 2026-11-26; [SAM-bf433b925a7541e8a94bd1217525992d](https://sam.gov/workspace/contract/opp/bf433b925a7541e8a94bd1217525992d/view) 2026-11-25; [SAM-ad9932fc0fb4447bb35893cb3741fe48](https://sam.gov/workspace/contract/opp/ad9932fc0fb4447bb35893cb3741fe48/view) 2026-11-24.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md; signals_summary.csv row us-forecasts", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "18 exact-identifier pairs and 552 title-matched pairs out of 6,644 forecast records; the other upstream (VA budget imaging-room projects, 5 of about 34 followed by a SAM tender) is hand-read and has no file"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/us-sam-notices-matched-apfs.jsonl (536 tenders). Thresholds: lab/bench.py, top of file.
