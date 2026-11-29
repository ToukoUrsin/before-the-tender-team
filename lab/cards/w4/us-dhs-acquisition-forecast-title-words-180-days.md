# PROVEN: United States: DHS acquisition forecast records, matched to SAM.gov notices by sub-agency and title words within 180 days

**Idea.** A US department publishes a forecast record for each planned contract; a SAM.gov notice from the same sub-agency later carries two of the record's distinctive title words.
**Rule.** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 180 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** DHS Acquisition Planning Forecast System (APFS), public forecast list, 15 archived copies 2023 to 2026 plus the live list

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6063 in the file, 5463 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 1597 of 5463 (95% interval 28% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 29%; n=5463) |
| Baseline 2: matched organisations without the signal | 0.1% (5 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.76 (95% interval 1.63 to 1.89) |
| Lift over matched organisations | 290.45 (95% interval 125.85 to 670.34) |
| Lead time (signal to tender) | median 46.0 days; middle half 18.0 to 92.0; 62% at least 30 days ahead (n=1597) |
| Real tenders in scope | 33417; caught 2432 (7.3%); missed 30985 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 5631 | 22% (1220) | 5.0% (1670 of 33417) | 2.00 |
| balanced | 180 | 5463 | 29% (1597) | 7.3% (2432 of 33417) | 1.76 |
| wide | 365 | 5028 | 36% (1819) | 11% (3524 of 33417) | 1.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5463 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 28% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.76 (95% interval 1.63 to 1.89) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 290.45 (95% interval 125.85 to 670.34) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-31: before 27% (1046 of 3827), after 34% (551 of 1636)

## Leakage
- Signals with any linked tender: 2296. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 158 (9.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-31: before 27% (1046 of 3827), after 34% (551 of 1636). Holds.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-08-18: US COAST GUARD, USCG 175 WLM MMA Tank Level Indicator System | NAICS 334419 - Other Electronic Component Manufacturing | first archived copy 20230422123109 (F2022059452). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2023-02-14.  
  **Happened** 2022-08-25, 7 days later: US COAST GUARD, 175' WLM TANK LEVEL INDICATING SYSTEM. [sam:c4ad9f1820ac4478902edbe0a756cfc1](https://sam.gov/opp/c4ad9f1820ac4478902edbe0a756cfc1/view)
- **Saw** 2024-01-18: US COAST GUARD, PROCUREMENT OF RESCUE HOIST ASSEMBLY | NAICS 336413 - Other Aircraft Parts and Auxiliary Equipment Manufacturing | first archived copy 20240530010339 (F2023060442). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2024-07-16.  
  **Happened** 2024-02-05, 18 days later: US COAST GUARD, Repair and Overhaul Rescue Hoist Assembly. [sam:6d23abe1cc874c2dad200ad133c88004](https://sam.gov/opp/6d23abe1cc874c2dad200ad133c88004/view)
- **Saw** 2024-04-11: US COAST GUARD, TRACEN CAPE MAY Housing Maintenance Services | NAICS 561210 - Facilities Support Services | first archived copy 20240530010339 (F2024065924). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2024-10-08.  
  **Happened** 2024-05-27, 46 days later: US COAST GUARD, TRACEN CAPE MAY BUS SERVICE. [sam:70542fc6ab0d419f8571d47a5d186bd9](https://sam.gov/opp/70542fc6ab0d419f8571d47a5d186bd9/view)
- **Saw** 2025-05-01: US COAST GUARD, CG-931 MAMS Software and Hardware contract | NAICS 541512 - Computer Systems Design Services | first archived copy 20250523134902 (F2025070143). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2025-10-28.  
  **Happened** 2025-09-18, 140 days later: US COAST GUARD, Notice of Proposed Contract Action for USCG Replacement Hardware for Sea Commander Operator Training System. [sam:aa12320d1c8c4819b6a01ae21d733782](https://sam.gov/opp/aa12320d1c8c4819b6a01ae21d733782/view)
- **Saw** 2025-09-22: US COAST GUARD, KIMBALL DS FQ4 FY26 | NAICS 336611 - Ship Building and Repairing | first archived copy 20251007025325 (F2025071484). [source](https://apfs-cloud.dhs.gov/forecast/)  
  **Predicted** If DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 180 days. Window closes 2026-03-21.  
  **Happened** 2025-12-23, 92 days later: US COAST GUARD, USCGC CALHOUN FQ4 FY26. [sam:f9f441f2d5264495844d9769b6129167](https://sam.gov/opp/f9f441f2d5264495844d9769b6129167/view)

Signals with no tender (false alarms): 2020-12-01 US CUSTOMS AND BORDER PROTECTION (F2021053048); 2023-08-24 US IMMIGRATION AND CUSTOMS ENFORCEMENT (F2023063812); 2025-01-14 OFFICE OF PROCUREMENT OPERATIONS (*F2024067029).
Tenders with no signal (misses): [sam:30ba00f705114cc1b62c8db8fb9983ea](https://sam.gov/opp/30ba00f705114cc1b62c8db8fb9983ea/view) 2026-11-27; [sam:63c49a928ca5458fbf4784ddcdc02a1f](https://sam.gov/opp/63c49a928ca5458fbf4784ddcdc02a1f/view) 2026-11-27; [sam:66f737222a014809b7a680af67f5ff42](https://sam.gov/opp/66f737222a014809b7a680af67f5ff42/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/us-forecasts.md", "n_signals": 6644, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "552 title-matched pairs out of 6,644 forecast records in the earlier run (different matching, no baseline)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-01 to 2026-11-27; plus lab/corpus_extra/us-sam-dhs-notices-full-titles.jsonl (43950 tenders). Thresholds: lab/bench.py, top of file.
