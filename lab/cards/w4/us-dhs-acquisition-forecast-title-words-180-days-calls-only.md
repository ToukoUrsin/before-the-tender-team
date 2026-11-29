# PROVEN: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and title words within 180 days (solicitations only)

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries two of the record's distinctive title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov solicitation from the same sub-agency whose title carries two of the record's distinctive title words within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6063 in the file, 5463 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 1125 of 5463 (95% interval 20% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 21%; n=5463) |
| Baseline 2: matched organisations without the signal | 0.0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.83 (95% interval 1.67 to 2.00) |
| Lift over matched organisations | 1023.18 (95% interval 157.80 to 6634.22) |
| Lead time (signal to tender) | median 57.0 days; middle half 22.0 to 102.0; 69% at least 30 days ahead (n=1125) |
| Real tenders in scope | 24708; caught 1427 (5.8%); missed 23281 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 5631 | 15% (831) | 4.0% (980 of 24708) | 2.01 |
| balanced | 180 | 5463 | 21% (1125) | 5.8% (1427 of 24708) | 1.83 |
| wide | 365 | 5028 | 27% (1370) | 8.6% (2131 of 24708) | 1.63 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5463 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 20% to 22% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.83 (95% interval 1.67 to 2.00) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1023.18 (95% interval 157.80 to 6634.22) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 57.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-31: before 19% (714 of 3827), after 25% (411 of 1636)

## Leakage
- Signals with any linked tender: 1756. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 78 (6.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-31: before 19% (714 of 3827), after 25% (411 of 1636). Holds.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-17: US COAST GUARD, USCGC VIGILANT FY25 Aviation Availability | NAICS 336611 - Ship Building and Repairing | first archived copy 20240530010339 (F2024066206). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov solicitation from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2024-11-13.  
  **Happened** 2024-08-27, 102 days later: US COAST GUARD, Aviation Availability: USCGC ALERT FY25 AA. [sam:e0c2ec85f0174f34bef50d54bbbb39c4](https://sam.gov/opp/e0c2ec85f0174f34bef50d54bbbb39c4/view)
- **Saw** 2025-11-12: US COAST GUARD, Various Avionic Components | NAICS 336413 - Other Aircraft Parts and Auxiliary Equipment Manufacturing | first archived copy 20251230165138 (F2026072285). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov solicitation from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2026-05-11.  
  **Happened** 2026-04-10, 149 days later: US COAST GUARD, Various Avionic Components. [sam:68a2c212d6c24c6d9d87671a2e2f6830](https://sam.gov/opp/68a2c212d6c24c6d9d87671a2e2f6830/view)
- **Saw** 2025-11-18: US COAST GUARD, USCGC KANKAKEE (WLR 75500) FY26 Dry-dock Maintenance Availability | NAICS 336611 - Ship Building and Repairing | first archived copy 20251230165138 (*F2025070181). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov solicitation from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2026-05-17.  
  **Happened** 2025-12-10, 22 days later: US COAST GUARD, USCGC KANKAKEE (WLR 75500) FY26 Dry Dock Availability. [sam:d9803da830c8454189baa1dac0e34b90](https://sam.gov/opp/d9803da830c8454189baa1dac0e34b90/view)
- **Saw** 2025-12-02: US COAST GUARD, USCGC THETIS FY26 Dry Dock Availability | NAICS 336611 - Ship Building and Repairing | first archived copy 20251230165138 (F2026072558). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov solicitation from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2026-05-31.  
  **Happened** 2025-12-10, 8 days later: US COAST GUARD, USCGC KANKAKEE (WLR 75500) FY26 Dry Dock Availability. [sam:d9803da830c8454189baa1dac0e34b90](https://sam.gov/opp/d9803da830c8454189baa1dac0e34b90/view)
- **Saw** 2026-02-25: US COAST GUARD, APS-143 RADAR COMPONENTS SPARES BUY | NAICS 336413 - Other Aircraft Parts and Auxiliary Equipment Manufacturing | first archived copy 20260309120528 (F2026072940). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov solicitation from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2026-08-24.  
  **Happened** 2026-04-23, 57 days later: US COAST GUARD, Procurement of APS-143C(V)3 radar system components for the HC-144 Aircraft.. [sam:8afd1ca472f5498b8b94ad5eb22b162e](https://sam.gov/opp/8afd1ca472f5498b8b94ad5eb22b162e/view)

Signals with no tender (false alarms): 2020-12-01 US CUSTOMS AND BORDER PROTECTION (F2021053048); 2023-08-24 OFFICE OF PROCUREMENT OPERATIONS (F2023061986); 2025-01-27 US CITIZENSHIP AND IMMIGRATION SERVICES (F2025069217).
Tenders with no signal (misses): [sam:30ba00f705114cc1b62c8db8fb9983ea](https://sam.gov/opp/30ba00f705114cc1b62c8db8fb9983ea/view) 2026-11-27; [sam:63c49a928ca5458fbf4784ddcdc02a1f](https://sam.gov/opp/63c49a928ca5458fbf4784ddcdc02a1f/view) 2026-11-27; [sam:66f737222a014809b7a680af67f5ff42](https://sam.gov/opp/66f737222a014809b7a680af67f5ff42/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
