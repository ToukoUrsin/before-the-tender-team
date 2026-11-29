# PROVEN: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and the three rarest title words

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries the record's three rarest title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest title words within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5010 in the file, 3490 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 418 of 3490 (95% interval 11% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.1% (organisation level; after the signal: 12%; n=3485) |
| Baseline 2: matched organisations without the signal | 0.0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 9.3% |
| Lift over random days | 2.94 (95% interval 2.44 to 3.53) |
| Lift over matched organisations | 380.45 (95% interval 58.60 to 2470.11) |
| Lead time (signal to tender) | median 100.0 days; middle half 41.2 to 216.0; 82% at least 30 days ahead (n=418) |
| Real tenders in scope | 33417; caught 726 (2.2%); missed 32691 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 4514 | 8.1% (365) | 1.4% (450 of 33417) | 4.25 |
| balanced | 540 | 3490 | 12% (418) | 2.2% (726 of 33417) | 2.94 |
| wide | 900 | 2324 | 13% (300) | 2.4% (784 of 33417) | 1.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3490 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.94 (95% interval 2.44 to 3.53) over a baseline of 4.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 380.45 (95% interval 58.60 to 2470.11) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 100.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-10: before 12% (283 of 2444), after 13% (135 of 1046)

## Leakage
- Signals with any linked tender: 581. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (5.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-10: before 12% (283 of 2444), after 13% (135 of 1046). Holds.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-31: US IMMIGRATION AND CUSTOMS ENFORCEMENT, O'Reilly Online Learning Subscription | NAICS 519290 - Web Search Portals and All Other Information Services | first archived copy 20230616211252 (F2023062592). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest title words within 540 days. Window closes 2024-11-21.  
  **Happened** 2023-06-14, 14 days later: US IMMIGRATION AND CUSTOMS ENFORCEMENT, Notice of Intent to Sole Source - O'Reilly Learning Online Library Subscription. [sam:38e0d3970ad04ed88c6f775d276462dd](https://sam.gov/opp/38e0d3970ad04ed88c6f775d276462dd/view)
- **Saw** 2023-07-05: OFFICE OF PROCUREMENT OPERATIONS, Armed Protective Security Officer (PSO) services at Plum Island Animal Disease Center (PIADC) | NAICS 561612 - Security Guards and Patrol Services | first archived copy 20230807135932 (F2023062363). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest title words within 540 days. Window closes 2024-12-26.  
  **Happened** 2024-02-06, 216 days later: OFFICE OF PROCUREMENT OPERATIONS, Protective Security Officer (PSO) services and Technical and Support positions at Plum Island Animal Disease Center (PIADC). [sam:61cad4b8997341bda91b28224eff600d](https://sam.gov/opp/61cad4b8997341bda91b28224eff600d/view)
- **Saw** 2023-08-30: US COAST GUARD, Construction Inspection Services, Sector New York Fort Wadsworth Housing | NAICS 541330 - Engineering Services | first archived copy 20230904210341 (F2023064011). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest title words within 540 days. Window closes 2025-02-20.  
  **Happened** 2024-08-27, 363 days later: US COAST GUARD, REBUILD FAMILY HOUSING FORT WADSWORTH PHASE I AT U. S. COAST GUARD SECTOR NEW YORK, STATEN ISLAND, NY. [sam:fcfc5318149f4beab5d1d6677180841c](https://sam.gov/opp/fcfc5318149f4beab5d1d6677180841c/view)
- **Saw** 2024-07-11: US COAST GUARD, Gas Turbine Engine (APU), P/N 3800599-1, overhaul | NAICS 336413 - Other Aircraft Parts and Auxiliary Equipment Manufacturing | first archived copy 20240726154739 (F2024065860). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest title words within 540 days. Window closes 2026-01-02.  
  **Happened** 2024-08-21, 41 days later: US COAST GUARD, Overhaul of Gas Turbine – Auxiliary Power Unit (APU). [sam:a9f9981c705d41a0846f3f3725a6d924](https://sam.gov/opp/a9f9981c705d41a0846f3f3725a6d924/view)
- **Saw** 2025-04-14: US COAST GUARD, Foreign Military Sales (FMS) Follow On Technical Support (FOTS) IDIQ | NAICS 541330 - Engineering Services | first archived copy 20250523134902 (*F2025069630). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest title words within 540 days. Window closes 2026-10-06.  
  **Happened** 2025-07-22, 99 days later: US COAST GUARD, Foreign Military Sales (FMS) Follow On Technical Support (FOTS) IDIQ. [sam:b5a1b33acc624e7a8106d0d3f0772131](https://sam.gov/opp/b5a1b33acc624e7a8106d0d3f0772131/view)

Signals with no tender (false alarms): 2021-06-16 US COAST GUARD (F2021054791); 2023-07-25 US COAST GUARD (*F2023061070); 2024-06-10 FEDERAL EMERGENCY MANAGEMENT AGENCY (F2024066265).
Tenders with no signal (misses): [sam:30ba00f705114cc1b62c8db8fb9983ea](https://sam.gov/opp/30ba00f705114cc1b62c8db8fb9983ea/view) 2026-11-27; [sam:63c49a928ca5458fbf4784ddcdc02a1f](https://sam.gov/opp/63c49a928ca5458fbf4784ddcdc02a1f/view) 2026-11-27; [sam:66f737222a014809b7a680af67f5ff42](https://sam.gov/opp/66f737222a014809b7a680af67f5ff42/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
