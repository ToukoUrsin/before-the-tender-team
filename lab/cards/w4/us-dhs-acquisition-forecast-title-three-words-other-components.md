# PROVEN: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and three title words (all sub-agencies except the Coast Guard)

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries three of the record's distinctive title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries three of the record's distinctive title words within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2363 in the file, 1809 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 258 of 1809 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 14%; n=1809) |
| Baseline 2: matched organisations without the signal | 0.2% (6 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.03 (95% interval 1.66 to 2.48) |
| Lift over matched organisations | 60.12 (95% interval 23.23 to 155.57) |
| Lead time (signal to tender) | median 85.0 days; middle half 28.0 to 191.5; 74% at least 30 days ahead (n=258) |
| Real tenders in scope | 8514; caught 446 (5.2%); missed 8068 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2212 | 10% (232) | 3.5% (299 of 8514) | 3.25 |
| balanced | 540 | 1809 | 14% (258) | 5.2% (446 of 8514) | 2.03 |
| wide | 900 | 1228 | 17% (204) | 5.7% (486 of 8514) | 1.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1809 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.03 (95% interval 1.66 to 2.48) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 60.12 (95% interval 23.23 to 155.57) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-27: before 14% (182 of 1271), after 14% (76 of 538)

## Leakage
- Signals with any linked tender: 350. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 17 (6.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-27: before 14% (182 of 1271), after 14% (76 of 538). Holds.

## Organisations
- 8 organisations in the signals, 8 found as buyers in the corpus (8 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-03: US IMMIGRATION AND CUSTOMS ENFORCEMENT, Professional Analytical Support Services at the Immigration And Customs Enforcement (ICE) Pacific Enforcement Response Center (PERC) | NAICS 541611 - Administrative Management and General Management Consulting Services | first archived copy 20230422123109 (F2023061759). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries three of the record's distinctive title words within 540 days. Window closes 2024-09-24.  
  **Happened** 2023-04-13, 10 days later: US IMMIGRATION AND CUSTOMS ENFORCEMENT, Professional Analytical Support Services at the Pacific Enforcement Response Center. [sam:7564ba0d6d9745748ae422c5fcaa738c](https://sam.gov/opp/7564ba0d6d9745748ae422c5fcaa738c/view)
- **Saw** 2023-06-01: TRANSPORTATION SECURITY ADMINISTRATION, Procurement of Screening Partnership Program at BZN | NAICS 561612 - Security Guards and Patrol Services | first archived copy 20230616211252 (F2023062493). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries three of the record's distinctive title words within 540 days. Window closes 2024-11-22.  
  **Happened** 2024-06-20, 385 days later: TRANSPORTATION SECURITY ADMINISTRATION, Screening Partnership Program Follow-On Industry Day 2024. [sam:ded7f7b507834b19ae542c827b7637f4](https://sam.gov/opp/ded7f7b507834b19ae542c827b7637f4/view)
- **Saw** 2023-07-13: OFFICE OF PROCUREMENT OPERATIONS, Cognitive Sensor Network (CSN) Enhancements and Upgrades | NAICS 928110 - National Security | first archived copy 20230807135932 (F2023062769). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries three of the record's distinctive title words within 540 days. Window closes 2025-01-03.  
  **Happened** 2024-01-19, 190 days later: OFFICE OF PROCUREMENT OPERATIONS, Cognitive Sensor Network Enhancements. [sam:e7539696dd4142ee85e0ece6e80044a1](https://sam.gov/opp/e7539696dd4142ee85e0ece6e80044a1/view)
- **Saw** 2024-04-17: OFFICE OF PROCUREMENT OPERATIONS, Cybersecurity Skills Development Program | NAICS 611710 - Educational Support Services | first archived copy 20240530010339 (*F2024064823). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries three of the record's distinctive title words within 540 days. Window closes 2025-10-09.  
  **Happened** 2024-07-10, 84 days later: OFFICE OF PROCUREMENT OPERATIONS, Cybersecurity Skills Development Program. [sam:928dbbc86c424af1842c6c2f8aa33a85](https://sam.gov/opp/928dbbc86c424af1842c6c2f8aa33a85/view)
- **Saw** 2024-12-31: OFFICE OF PROCUREMENT OPERATIONS, Cybersecurity and Infrastructure Security Agency (CISA) Governance Support | NAICS 541511 - Custom Computer Programming Services | first archived copy 20250407154318 (*F2024067104). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries three of the record's distinctive title words within 540 days. Window closes 2026-06-24.  
  **Happened** 2025-01-28, 28 days later: OFFICE OF PROCUREMENT OPERATIONS, Cybersecurity & Infrastructure Security Agency (CISA) Future Forward Series. [sam:5c4418e39ba54c33b1c20108199a11fb](https://sam.gov/opp/5c4418e39ba54c33b1c20108199a11fb/view)

Signals with no tender (false alarms): 2022-01-31 US CUSTOMS AND BORDER PROTECTION (F2022057294); 2023-07-21 US IMMIGRATION AND CUSTOMS ENFORCEMENT (F2023063138); 2024-06-04 US CUSTOMS AND BORDER PROTECTION (*F2024065442).
Tenders with no signal (misses): [sam:4cdc14eb87bd49caa5014b3b6add7c81](https://sam.gov/opp/4cdc14eb87bd49caa5014b3b6add7c81/view) 2026-11-25; [sam:926e4dc991014cc5b49f2d11bf66f060](https://sam.gov/opp/926e4dc991014cc5b49f2d11bf66f060/view) 2026-11-24; [sam:024bf747f4b24a69bde05de5f9ce7243](https://sam.gov/opp/024bf747f4b24a69bde05de5f9ce7243/view) 2026-11-23.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
