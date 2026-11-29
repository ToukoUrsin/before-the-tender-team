# PARTIAL: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and title words

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries two of the record's distinctive title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.40 (95% interval 1.32 to 1.49) over a baseline of 28%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 6063 in the file, 4255 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 1688 of 4255 (95% interval 38% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 40%; n=4245) |
| Baseline 2: matched organisations without the signal | 0.2% (5 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.40 (95% interval 1.32 to 1.49) |
| Lift over matched organisations | 149.42 (95% interval 83.37 to 267.81) |
| Lead time (signal to tender) | median 85.0 days; middle half 28.0 to 210.2; 74% at least 30 days ahead (n=1688) |
| Real tenders in scope | 33417; caught 4026 (12%); missed 29391 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 5463 | 29% (1597) | 7.3% (2432 of 33417) | 1.79 |
| balanced | 540 | 4255 | 40% (1688) | 12% (4026 of 33417) | 1.40 |
| wide | 900 | 2845 | 45% (1294) | 14% (4567 of 33417) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4255 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 38% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.40 (95% interval 1.32 to 1.49) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 149.42 (95% interval 83.37 to 267.81) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-09: before 39% (1165 of 2985), after 41% (523 of 1270)

## Leakage
- Signals with any linked tender: 2556. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 103 (6.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-09: before 39% (1165 of 2985), after 41% (523 of 1270). Holds.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-23: US COAST GUARD, USCGC ABBIE BURGESS (WLM 553) FY23 Dockside Maintenance Availability | NAICS 336611 - Ship Building and Repairing | first archived copy 20230422123109 (F2022059577). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2024-02-14.  
  **Happened** 2022-09-02, 10 days later: US COAST GUARD, Overhauling of Engine room Ventilation Fan on CGC Abbie Burgess. [sam:01d4c39a17524cbc82bb67c7a349ac2d](https://sam.gov/opp/01d4c39a17524cbc82bb67c7a349ac2d/view)
- **Saw** 2023-04-26: US COAST GUARD, USCG VTS Alaska & Rescue 21 Alaska VHF Communication System Organizational Maintenance - Follow on | NAICS 541330 - Engineering Services | first archived copy 20230616211252 (F2023061995). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2024-10-17.  
  **Happened** 2023-07-20, 85 days later: US COAST GUARD, United States Coast Guard, Rescue 21 Western Rivers VHF Communication System Organizational Maintenance. [sam:a984492ae77342e0935224dc3de7eaa1](https://sam.gov/opp/a984492ae77342e0935224dc3de7eaa1/view)
- **Saw** 2024-12-31: OFFICE OF PROCUREMENT OPERATIONS, Cybersecurity and Infrastructure Security Agency (CISA) Governance Support | NAICS 541511 - Custom Computer Programming Services | first archived copy 20250407154318 (*F2024067104). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-06-24.  
  **Happened** 2025-01-28, 28 days later: OFFICE OF PROCUREMENT OPERATIONS, Cybersecurity & Infrastructure Security Agency (CISA) Future Forward Series. [sam:5c4418e39ba54c33b1c20108199a11fb](https://sam.gov/opp/5c4418e39ba54c33b1c20108199a11fb/view)
- **Saw** 2025-01-27: OFFICE OF PROCUREMENT OPERATIONS, Medical Surveillance Support | NAICS 621340 - Offices of Physical, Occupational and Speech Therapists, and Audiologists | first archived copy 20250407154318 (F2025069019). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-07-21.  
  **Happened** 2026-02-10, 379 days later: OFFICE OF PROCUREMENT OPERATIONS, Enterprise Medical Surveillance and Occupational Medicine Services. [sam:389f6aeb9c2a4a2d9cc263a820095924](https://sam.gov/opp/389f6aeb9c2a4a2d9cc263a820095924/view)
- **Saw** 2025-05-08: US COAST GUARD, USCGC JOSEPH NAPIER DINING AND LODGING | NAICS 721110 - Hotels (except Casino Hotels) and Motels | first archived copy 20250523134902 (*F2024066256). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. Window closes 2026-10-30.  
  **Happened** 2025-12-04, 210 days later: US COAST GUARD, Polar Star Dining and Lodging FY 26. [sam:f2af30598671451db8422686123302a5](https://sam.gov/opp/f2af30598671451db8422686123302a5/view)

Signals with no tender (false alarms): 2022-02-08 US COAST GUARD (F2022057200); 2023-07-27 US IMMIGRATION AND CUSTOMS ENFORCEMENT (F2023063139); 2024-06-11 TRANSPORTATION SECURITY ADMINISTRATION (F2024066455).
Tenders with no signal (misses): [sam:30ba00f705114cc1b62c8db8fb9983ea](https://sam.gov/opp/30ba00f705114cc1b62c8db8fb9983ea/view) 2026-11-27; [sam:63c49a928ca5458fbf4784ddcdc02a1f](https://sam.gov/opp/63c49a928ca5458fbf4784ddcdc02a1f/view) 2026-11-27; [sam:4cdc14eb87bd49caa5014b3b6add7c81](https://sam.gov/opp/4cdc14eb87bd49caa5014b3b6add7c81/view) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
