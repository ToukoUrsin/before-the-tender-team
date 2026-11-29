# PARTIAL: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and title words (Coast Guard)

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries two of the record's distinctive title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.39 (95% interval 1.30 to 1.49) over a baseline of 40%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3013 in the file, 1914 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 1070 of 1914 (95% interval 54% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 56%; n=1913) |
| Baseline 2: matched organisations without the signal | 1.4% (5 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 1.39 (95% interval 1.30 to 1.49) |
| Lift over matched organisations | 40.70 (95% interval 27.79 to 59.62) |
| Lead time (signal to tender) | median 79.5 days; middle half 28.0 to 204.0; 74% at least 30 days ahead (n=1070) |
| Real tenders in scope | 24903; caught 2680 (11%); missed 22223 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2608 | 41% (1079) | 6.3% (1580 of 24903) | 1.72 |
| balanced | 540 | 1914 | 56% (1070) | 11% (2680 of 24903) | 1.39 |
| wide | 900 | 1256 | 62% (774) | 12% (3077 of 24903) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1914 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 54% to 58% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.39 (95% interval 1.30 to 1.49) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.70 (95% interval 27.79 to 59.62) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-25: before 55% (737 of 1348), after 59% (333 of 566)

## Leakage
- Signals with any linked tender: 1670. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 61 (5.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-25: before 55% (737 of 1348), after 59% (333 of 566). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-20: US COAST GUARD, HAMILTON DS FQ4 FY23 | NAICS 336611 - Ship Building and Repairing | first archived copy 20230422123109 (F2023060366). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2024-07-13.  
  **Happened** 2023-01-31, 11 days later: US COAST GUARD, HAMILTON DS FQ4 FY23. [sam:c2f66e39e6494950845941d3d3ce8e9e](https://sam.gov/opp/c2f66e39e6494950845941d3d3ce8e9e/view)
- **Saw** 2023-06-29: US COAST GUARD, 23946241 FY24 Waterfront Inspections at CEU Miami in Miami, FL | NAICS 237990 - Other Heavy and Civil Engineering Construction | first archived copy 20230807135932 (*F2023062904). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2024-12-20.  
  **Happened** 2024-01-19, 204 days later: US COAST GUARD, CEU Miami Loading Dock Automatic Doors. [sam:04a8c1507c0044348e5f775a74a58b53](https://sam.gov/opp/04a8c1507c0044348e5f775a74a58b53/view)
- **Saw** 2023-08-30: US COAST GUARD, Sector New York Fort Wadsworth Housing | NAICS 236220 - Commercial and Institutional Building Construction | first archived copy 20230904210341 (F2023064010). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2025-02-20.  
  **Happened** 2024-08-27, 363 days later: US COAST GUARD, REBUILD FAMILY HOUSING FORT WADSWORTH PHASE I AT U. S. COAST GUARD SECTOR NEW YORK, STATEN ISLAND, NY. [sam:fcfc5318149f4beab5d1d6677180841c](https://sam.gov/opp/fcfc5318149f4beab5d1d6677180841c/view)
- **Saw** 2024-08-15: US COAST GUARD, Full Food Service | NAICS 722310 - Food Service Contractors | first archived copy 20250407154318 (F2024067468). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-02-06.  
  **Happened** 2024-09-12, 28 days later: US COAST GUARD, Full Food Services, Cape May Training Center, Cape May, NJ. [sam:eaea6f357e8244c8b9d023ab0c26065b](https://sam.gov/opp/eaea6f357e8244c8b9d023ab0c26065b/view)
- **Saw** 2025-05-13: US COAST GUARD, Aviation Life Support Equipment (ALSE) and Garments | NAICS 315990 - Apparel Accessories and Other Apparel Manufacturing | first archived copy 20250523134902 (*F2025069156). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-11-04.  
  **Happened** 2025-07-31, 79 days later: US COAST GUARD, Aircraft Maintenance and Aviation Life Support Equipment (ALSE) Maintenance and Support. [sam:d1517abb1e0a4adf960317103bd5fa07](https://sam.gov/opp/d1517abb1e0a4adf960317103bd5fa07/view)

Signals with no tender (false alarms): 2022-02-08 US COAST GUARD (F2022057200); 2023-08-22 US COAST GUARD (*F2022059319); 2024-06-12 US COAST GUARD (F2024066607).
Tenders with no signal (misses): [sam:30ba00f705114cc1b62c8db8fb9983ea](https://sam.gov/opp/30ba00f705114cc1b62c8db8fb9983ea/view) 2026-11-27; [sam:63c49a928ca5458fbf4784ddcdc02a1f](https://sam.gov/opp/63c49a928ca5458fbf4784ddcdc02a1f/view) 2026-11-27; [sam:5a72eecc313b45f5bba935ac1e45d0a0](https://sam.gov/opp/5a72eecc313b45f5bba935ac1e45d0a0/view) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
