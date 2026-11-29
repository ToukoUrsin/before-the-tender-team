# PARTIAL: United States (Texas): state building-work registration naming a machine room or laboratory (MRI, CT, PET, linear accelerator, catheter lab, imaging, operating room, lab) by a public academic or state health buyer, then its tender

**Idea.** The Texas building-work register names the machine the room is built for (for example "WA1.722 MRI Replacement"); the public hospital then tenders the building work around the machine on the state bid board.
**Rule.** If a Texas public academic or state health buyer registers a building job naming a machine room or laboratory in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Department of Licensing and Regulation, TABS project register (public search)

**Verdict: PARTIAL.** fails: hit rate (3.9%, 95% interval 1.7% to 8.8% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.71 (95% interval 0.44 to 6.63) over a baseline of 2.1%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.61 to 196.90) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-08-23: before 4.5% (4 of 89), after 2.6% (1 of 39))

| | |
|---|---|
| Signals | 204 in the file, 128 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.9%: 5 of 128 (95% interval 1.7% to 8.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 3.9%; n=128) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 4.7% |
| Lift over random days | 1.71 (95% interval 0.44 to 6.63) |
| Lift over matched organisations | 11.00 (95% interval 0.61 to 196.90) |
| Lead time (signal to tender) | median 99.0 days; middle half 45.0 to 118.0; 80% at least 30 days ahead (n=5) |
| Real tenders in scope | 3321; caught 5 (0.1%); missed 3316 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 143 | 3.5% (5) | 0.1% (5 of 3321) | 3.21 |
| balanced | 365 | 128 | 3.9% (5) | 0.1% (5 of 3321) | 1.71 |
| wide | 540 | 114 | 4.4% (5) | 0.1% (5 of 3321) | 2.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 128 scoreable signals (need 30)
- FAIL **hit rate**: 3.9%, 95% interval 1.7% to 8.8% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.71 (95% interval 0.44 to 6.63) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.61 to 196.90) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 99.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-23: before 4.5% (4 of 89), after 2.6% (1 of 39)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-23: before 4.5% (4 of 89), after 2.6% (1 of 39). Does not hold.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-02: UT Southwestern Medical Center Dallas, UTSW MMC - Imaging Suite | UT Southwestern Moncrief Medical Center | $2,400,000 | Renovation/Alteration | Fit out of an existing shell space for an imaging suite for MRI, CT, X-Ray, and Ultrasound. (TABS2023013106). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2023013106)  
  **Predicted** If a Texas public academic or state health buyer registers a building job naming a machine room or laboratory in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2024-03-01.  
  **Happened** 2023-06-09, 99 days later: UT Southwestern Medical Center Dallas, Moncrief MT Imaging Expansion. [esbd:FY2023-RFP-HC-00021](https://www.txsmartbuy.gov/esbd/FY2023-RFP-HC-00021)
- **Saw** 2023-09-22: Ut Health Center At Tyler, Biomedical Research Facility - B Wing | University of Texas Health Science Center at Tyler Biomedical Research Building | $2,400,000 | Renovation/Alteration | Renovation of existing level 1 lab spaces and the adjoining corridor space. (TABS2024001549). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024001549)  
  **Predicted** If a Texas public academic or state health buyer registers a building job naming a machine room or laboratory in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2024-09-21.  
  **Happened** 2023-11-06, 45 days later: Ut Health Center At Tyler, Biomedical Research 'B' Wing Renovations-Phase 1. [esbd:UTHSCT2024-0001](https://www.txsmartbuy.gov/esbd/UTHSCT2024-0001)
- **Saw** 2024-05-28: UT Southwestern Medical Center Dallas, 731363 - Y7.208 and 216 Lab Renovation | Cecil H. and Ida Green Biomedical Research Building | $1,800,000 | Renovation/Alteration | Renovate 2,480 sf of an existing laboratory space into new general laboratories and Tissue Culture Rooms. (TABS2024019446). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024019446)  
  **Predicted** If a Texas public academic or state health buyer registers a building job naming a machine room or laboratory in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2025-05-28.  
  **Happened** 2024-10-08, 133 days later: UT Southwestern Medical Center Dallas, Y7 Lab Renovations. [esbd:FY2025-RFP-HC-00129](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00129)
- **Saw** 2024-07-30: UT Southwestern Medical Center Dallas, UTSW PET-CT Renovation | UTSW PET-CT Renovation | $7,252,944 | Renovation/Alteration | Demolition and renovation of Level 2 to include PET-CT equipment, support spaces, patient prep spaces, including uptake rooms, hot lab, PET CT Room, staff contr (TABS2024024258). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024024258)  
  **Predicted** If a Texas public academic or state health buyer registers a building job naming a machine room or laboratory in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2025-07-30.  
  **Happened** 2024-08-16, 17 days later: UT Southwestern Medical Center Dallas, PET-CT POB HA2.114 Renovations. [esbd:FY2024-RFP-HC-00125](https://www.txsmartbuy.gov/esbd/FY2024-RFP-HC-00125)
- **Saw** 2025-05-07: UT Southwestern Medical Center Dallas, WA1.722 UTSW MRI Replacement | Outpatient Building | $1,400,000 | Renovation/Alteration | 3T MRI Replacement in Medical Office Building (TABS2025018500). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025018500)  
  **Predicted** If a Texas public academic or state health buyer registers a building job naming a machine room or laboratory in the TABS register, expect its tender on the state bid board naming the same room or unit within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-09-02, 118 days later: UT Southwestern Medical Center Dallas, WA1.722 3T MRI Replacement. [esbd:FY2025-RFP-HC-00175](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00175)

Signals with no tender (false alarms): 2022-09-07 UT MD Anderson Cancer Center (TABS2023000398); 2023-08-31 UT Medical Branch (Galveston) (TABS2023027224); 2024-07-23 UT MD Anderson Cancer Center (TABS2024023648).
Tenders with no signal (misses): [esbd:HHS0018231](https://www.txsmartbuy.gov/esbd/HHS0018231) 2026-11-25; [esbd:HHS0018192](https://www.txsmartbuy.gov/esbd/HHS0018192) 2026-11-23; [esbd:HHS0018233](https://www.txsmartbuy.gov/esbd/HHS0018233) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-25; plus lab/corpus_extra/w4us-tx-esbd-health-pool.jsonl (3391 tenders). Thresholds: lab/bench.py, top of file.
