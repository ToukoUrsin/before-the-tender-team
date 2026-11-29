# PARTIAL: United States: Department of Homeland Security acquisition forecast records

**Idea.** A US department publishes a forecast record for each planned contract with an estimated solicitation date; the SAM.gov notice later quotes the forecast number.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PARTIAL.** fails: hit rate (0.4%, 95% interval 0.3% to 0.7% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6479 in the file, 4571 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.4%: 19 of 4571 (95% interval 0.3% to 0.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=4558) |
| Baseline 2: matched organisations without the signal | 80% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.25 (95% interval 1.23 to 1.27) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 21 codes ever seen in a notice |
| Lead time (signal to tender) | median 94.0 days; middle half 45.5 to 177.5; 79% at least 30 days ahead (n=19) |
| Real tenders in scope | 33682; caught 20 (0.1%); missed 33662 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5853 | 0.2% (14) | 0.0% (14 of 33682) | 1.00 |
| balanced | 540 | 4571 | 0.4% (19) | 0.1% (20 of 33682) | 1.00 |
| wide | 900 | 3065 | 0.5% (15) | 0.1% (20 of 33682) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4571 scoreable signals (need 30)
- FAIL **hit rate**: 0.4%, 95% interval 0.3% to 0.7% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 21 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 9.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 94.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-08: before 0.5% (15 of 3203), after 0.3% (4 of 1368)

## Leakage
- Signals with any linked tender: 21. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 9.5%.
- Hits inside 7 days: 1 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 21; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-07-08: before 0.5% (15 of 3203), after 0.3% (4 of 1368). Holds.

## Organisations
- 95 organisations in the signals, 95 found as buyers in the corpus (95 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-09: Department of Homeland Security, USCIS, Communication Access Real-Time (CART) Translation Support Services for the Office of Equal Opportunity and Inclusion (OEOI) | NAICS 541930 - Translation and Interpretation Services | first archived copy 20230422123109 (F2023061007). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2024-07-02.  
  **Happened** 2023-06-21, 163 days later: US CITIZENSHIP AND IMMIGRATION SERVICES, USCIS Communication Access Real-time Translation (CART) Services. [sam:b5574e75dd0a41169dc5b108a51c050a](https://sam.gov/opp/b5574e75dd0a41169dc5b108a51c050a/view)
- **Saw** 2023-03-27: Department of Homeland Security, DHS HQ/CISA, Initiative Management Program Support Services (IMPSS) | NAICS 541611 - Administrative Management and General Management Consulting Services | first archived copy 20230422123109 (F2023061047). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2024-09-17.  
  **Happened** 2023-06-29, 94 days later: OFFICE OF PROCUREMENT OPERATIONS, Initiative Management and Program Support Services (IMPSS). [sam:642253b481d549b7bb91c934a300e759](https://sam.gov/opp/642253b481d549b7bb91c934a300e759/view)
- **Saw** 2023-07-21: Department of Homeland Security, USCG/DOL-9, AVIATION LIFE SUPPORT EQUIPMENT (ALSE) CONTRACT | NAICS 488190 - Other Support Activities for Air Transportation | first archived copy 20230807135932 (F2023063144). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2025-01-11.  
  **Happened** 2023-08-31, 41 days later: US COAST GUARD, AIR STATION KODIAK AIRCRAFT MAINTENANCE/AVIATION LIFE SUPPORT EQUIPMENT(ALSE) SERVICES. [sam:47fc9aa6b78042ebafaea3cfb90caf31](https://sam.gov/opp/47fc9aa6b78042ebafaea3cfb90caf31/view)
- **Saw** 2024-05-22: Department of Homeland Security, USCG/CG-912, USCG Academy Athletic Bus Contract | NAICS 485510 - Charter Bus Industry | first archived copy 20240530010339 (F2024066351). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2025-11-13.  
  **Happened** 2025-01-24, 247 days later: US COAST GUARD, BUS TRANSPORTATION SERVICES. [sam:ed528e60eb664bf7b0cbabf49b81169d](https://sam.gov/opp/ed528e60eb664bf7b0cbabf49b81169d/view)
- **Saw** 2024-07-15: Department of Homeland Security, USCG/CG-912, Engineering and Technical Support Services to support MSC vessel design review | NAICS 541330 - Engineering Services | first archived copy 20240726154739 (F2024066878). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice quoting that forecast number within 540 days. Window closes 2026-01-06.  
  **Happened** 2024-07-23, 8 days later: US COAST GUARD, Engineering and Technical Support Services to support MSC vessel design review. [sam:ed3dec50ec0f45449fbe6fc89bc759e2](https://sam.gov/opp/ed3dec50ec0f45449fbe6fc89bc759e2/view)

Signals with no tender (false alarms): 2020-12-01 Department of Homeland Security, CBP/Air and Marine (F2021053048); 2023-07-25 Department of Homeland Security, CBP/Facilities Managemen (F2023063168); 2024-06-06 Department of Homeland Security, FEMA (F2024066547).
Tenders with no signal (misses): [sam:30ba00f705114cc1b62c8db8fb9983ea](https://sam.gov/opp/30ba00f705114cc1b62c8db8fb9983ea/view) 2026-11-27; [sam:63c49a928ca5458fbf4784ddcdc02a1f](https://sam.gov/opp/63c49a928ca5458fbf4784ddcdc02a1f/view) 2026-11-27; [sam:66f737222a014809b7a680af67f5ff42](https://sam.gov/opp/66f737222a014809b7a680af67f5ff42/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md; signals_summary.csv row us-forecasts", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "18 exact-identifier pairs and 552 title-matched pairs out of 6,644 forecast records; the other upstream (VA budget imaging-room projects, 5 of about 34 followed by a SAM tender) is hand-read and has no file"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
