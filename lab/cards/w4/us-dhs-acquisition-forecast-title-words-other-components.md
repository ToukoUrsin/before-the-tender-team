# PARTIAL: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and title words (all components except the Coast Guard)

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries two of the record's distinctive title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.26 to 1.56) over a baseline of 19%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3050 in the file, 2341 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 618 of 2341 (95% interval 25% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 26%; n=2341) |
| Baseline 2: matched organisations without the signal | 2.6% (6 control organisations) |
| Same organisations, same length of time just before the signal | 27% |
| Lift over random days | 1.40 (95% interval 1.26 to 1.56) |
| Lift over matched organisations | 10.12 (95% interval 7.83 to 13.08) |
| Lead time (signal to tender) | median 92.0 days; middle half 28.2 to 237.0; 74% at least 30 days ahead (n=618) |
| Real tenders in scope | 8514; caught 1346 (16%); missed 7168 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2855 | 18% (518) | 10% (852 of 8514) | 1.90 |
| balanced | 540 | 2341 | 26% (618) | 16% (1346 of 8514) | 1.40 |
| wide | 900 | 1589 | 33% (520) | 18% (1490 of 8514) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2341 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 25% to 28% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.26 to 1.56) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.12 (95% interval 7.83 to 13.08) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 92.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-26: before 27% (450 of 1639), after 24% (168 of 702)

## Leakage
- Signals with any linked tender: 886. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 42 (6.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-26: before 27% (450 of 1639), after 24% (168 of 702). Holds.

## Organisations
- 8 organisations in the signals, 8 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-01: US IMMIGRATION AND CUSTOMS ENFORCEMENT, PolySwarm Platform Access | NAICS 513210 - Software Publishers | first archived copy 20230616211252 (F2023062639). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2024-11-22.  
  **Happened** 2024-07-02, 397 days later: US IMMIGRATION AND CUSTOMS ENFORCEMENT, PolySwarm Platform Access. [sam:d3f0660918494c7caa8b967f640ce072](https://sam.gov/opp/d3f0660918494c7caa8b967f640ce072/view)
- **Saw** 2024-04-01: US IMMIGRATION AND CUSTOMS ENFORCEMENT, Title III Monitoring and General Translation and Transcription Services | NAICS 541930 - Translation and Interpretation Services | first archived copy 20240530010339 (*F2024064677). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2025-09-23.  
  **Happened** 2024-07-02, 92 days later: US IMMIGRATION AND CUSTOMS ENFORCEMENT, Title III Monitoring, Translation and Transcription Services - RFI. [sam:0719fd548fd240b686d26b73000d63c9](https://sam.gov/opp/0719fd548fd240b686d26b73000d63c9/view)
- **Saw** 2024-07-26: FEDERAL EMERGENCY MANAGEMENT AGENCY, DR-4796-IA - Haul & Install, Maintenance & Deactivation of Transportable Temporary Housing Units | NAICS 236220 - Commercial and Institutional Building Construction | first archived copy 20240726154739 (F2024066977). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-01-17.  
  **Happened** 2025-03-17, 234 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, Alternate Transportable Temporary Housing Units - ATTHU. [sam:374d1e0ba9fd4d66ac54c720f0f122c9](https://sam.gov/opp/374d1e0ba9fd4d66ac54c720f0f122c9/view)
- **Saw** 2025-03-03: US CUSTOMS AND BORDER PROTECTION, RGV, LRT, DRT/BBT S TIM IDIQ | NAICS 237990 - Other Heavy and Civil Engineering Construction | first archived copy 20250407154318 (F2025068962). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-08-25.  
  **Happened** 2025-03-31, 28 days later: US CUSTOMS AND BORDER PROTECTION, Tactical Infrastructure (TI) Maintenance DRT, LRT, RGV. [sam:749c66a66d204a8391db1bc42d251b46](https://sam.gov/opp/749c66a66d204a8391db1bc42d251b46/view)
- **Saw** 2025-05-21: FEDERAL EMERGENCY MANAGEMENT AGENCY, Level II Armed Security Guards | NAICS 561612 - Security Guards and Patrol Services | first archived copy 20250523134902 (F2025069338). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-11-12.  
  **Happened** 2025-05-29, 8 days later: FEDERAL EMERGENCY MANAGEMENT AGENCY, 70FBR425I00000012 Request for Information (RFI) Armed Security Guards. [sam:627c4eaa52504a07bf1beda9e8019d85](https://sam.gov/opp/627c4eaa52504a07bf1beda9e8019d85/view)

Signals with no tender (false alarms): 2022-06-10 US CUSTOMS AND BORDER PROTECTION (F2022058484); 2023-07-25 US CUSTOMS AND BORDER PROTECTION (F2023062923); 2024-06-11 TRANSPORTATION SECURITY ADMINISTRATION (F2024066455).
Tenders with no signal (misses): [sam:4cdc14eb87bd49caa5014b3b6add7c81](https://sam.gov/opp/4cdc14eb87bd49caa5014b3b6add7c81/view) 2026-11-25; [sam:926e4dc991014cc5b49f2d11bf66f060](https://sam.gov/opp/926e4dc991014cc5b49f2d11bf66f060/view) 2026-11-24; [sam:024bf747f4b24a69bde05de5f9ce7243](https://sam.gov/opp/024bf747f4b24a69bde05de5f9ce7243/view) 2026-11-23.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
