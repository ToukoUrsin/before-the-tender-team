# PARTIAL: United States (Texas): state building-work registration (TDLR TABS) by a public academic hospital, then its construction tender

**Idea.** In Texas every building job of USD 50,000 or more must be registered with the state licensing department before work starts; the public register names the room (for example "WA1.722 MRI Replacement"), the cost and the start date, and the hospital then tenders the construction of that room.
**Rule.** If UT Southwestern Medical Center registers a building job in the Texas TABS register, expect its construction tender on the state bid board naming the same room or unit within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Department of Licensing and Regulation, TABS project register (public search)

**Verdict: PARTIAL.** fails: hit rate (8.1%, 95% interval 3.5% to 18% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 7.86 (95% interval 0.67 to 92.17) over a baseline of 0.3%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.62 to 194.78) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 167 in the file, 62 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.1%: 5 of 62 (95% interval 3.5% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 8.2%; n=61) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 7.86 (95% interval 0.67 to 92.17) |
| Lift over matched organisations | 11.00 (95% interval 0.62 to 194.78) |
| Lead time (signal to tender) | median 120.0 days; middle half 99.0 to 133.0; 80% at least 30 days ahead (n=5) |
| Real tenders in scope | 29; caught 8 (28%); missed 21 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 71 | 7.0% (5) | 24% (7 of 29) | 3.00 |
| balanced | 365 | 62 | 8.1% (5) | 28% (8 of 29) | 7.86 |
| wide | 540 | 50 | 12% (6) | 28% (8 of 29) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 62 scoreable signals (need 30)
- FAIL **hit rate**: 8.1%, 95% interval 3.5% to 18% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 7.86 (95% interval 0.67 to 92.17) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.62 to 194.78) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 120.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-28: before 8.5% (4 of 47), after 6.7% (1 of 15)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-28: before 8.5% (4 of 47), after 6.7% (1 of 15). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-02: UT Southwestern Medical Center Dallas, UTSW MMC - Imaging Suite | UT Southwestern Moncrief Medical Center | $2,400,000 | Renovation/Alteration | Fit out of an existing shell space for an imaging suite for MRI, CT, X-Ray, and Ultrasound. (TABS2023013106). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2023013106)  
  **Predicted** If UT Southwestern Medical Center registers a building job in the Texas TABS register, expect its construction tender on the state bid board naming the same room or unit within 365 days. Window closes 2024-03-01.  
  **Happened** 2023-06-09, 99 days later: UT Southwestern Medical Center Dallas, Moncrief MT Imaging Expansion. [esbd:FY2023-RFP-HC-00021](https://www.txsmartbuy.gov/esbd/FY2023-RFP-HC-00021)
- **Saw** 2023-12-04: UT Southwestern Medical Center Dallas, UTSW NC3 OFFICE CONVERSION | Seay Biomedical Building | $1,484,000 | Renovation/Alteration | INTERIOR CONVERSION OF EXISTING EXAM ROOMS ON THE 3RD FLOOR OF THE BUILDING TO OFFICES WITH CONFERENCE ROOMS, INCLUDES UPGRADES AND REPLACEMENT OF MECHANICAL, E (TABS2024006552). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024006552)  
  **Predicted** If UT Southwestern Medical Center registers a building job in the Texas TABS register, expect its construction tender on the state bid board naming the same room or unit within 365 days. Window closes 2024-12-03.  
  **Happened** 2024-04-02, 120 days later: UT Southwestern Medical Center Dallas, NC3 Clinic-Office Conversion. [esbd:FY2024-RFP-HC-00102](https://www.txsmartbuy.gov/esbd/FY2024-RFP-HC-00102)
- **Saw** 2024-01-23: UT Southwestern Medical Center Dallas, UTSW NM02 Integrative Therapies | UTSW NM CANCER CARE OUTPATIENT | $555,000 | Renovation/Alteration | Renovation of the existing shell space on level 2 of the NM Building into an integrative therapy space. State Lease #: undefined (TABS2024009839). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024009839)  
  **Predicted** If UT Southwestern Medical Center registers a building job in the Texas TABS register, expect its construction tender on the state bid board naming the same room or unit within 365 days. Window closes 2025-01-22.  
  **Happened** 2024-10-25, 276 days later: UT Southwestern Medical Center Dallas, NM02 Integrative Therapies Buildout Cancer Care Outpatient Building. [esbd:FY2025-RFP-HC-00133](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00133)
- **Saw** 2024-05-28: UT Southwestern Medical Center Dallas, 731363 - Y7.208 and 216 Lab Renovation | Cecil H. and Ida Green Biomedical Research Building | $1,800,000 | Renovation/Alteration | Renovate 2,480 sf of an existing laboratory space into new general laboratories and Tissue Culture Rooms. State Lease #: undefined (TABS2024019446). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024019446)  
  **Predicted** If UT Southwestern Medical Center registers a building job in the Texas TABS register, expect its construction tender on the state bid board naming the same room or unit within 365 days. Window closes 2025-05-28.  
  **Happened** 2024-10-08, 133 days later: UT Southwestern Medical Center Dallas, Y7 Lab Renovations. [esbd:FY2025-RFP-HC-00129](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00129)
- **Saw** 2024-07-30: UT Southwestern Medical Center Dallas, UTSW PET-CT Renovation | UTSW PET-CT Renovation | $7,252,944 | Renovation/Alteration | Demolition and renovation of Level 2 to include PET-CT equipment, support spaces, patient prep spaces, including uptake rooms, hot lab, PET CT Room, staff contr (TABS2024024258). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024024258)  
  **Predicted** If UT Southwestern Medical Center registers a building job in the Texas TABS register, expect its construction tender on the state bid board naming the same room or unit within 365 days. Window closes 2025-07-30.  
  **Happened** 2024-08-16, 17 days later: UT Southwestern Medical Center Dallas, PET-CT POB HA2.114 Renovations. [esbd:FY2024-RFP-HC-00125](https://www.txsmartbuy.gov/esbd/FY2024-RFP-HC-00125)

Signals with no tender (false alarms): 2022-09-20 UT Southwestern Medical Center Dallas (TABS2023001336); 2023-07-11 UT Southwestern Medical Center Dallas (TABS2023023269); 2024-05-01 UT Southwestern Medical Center Dallas (TABS2024017407).
Tenders with no signal (misses): [esbd:FY2026-RFP-HC-00199](https://www.txsmartbuy.gov/esbd/FY2026-RFP-HC-00199) 2026-01-12; [esbd:FY2026-RFQ-HC-00197](https://www.txsmartbuy.gov/esbd/FY2026-RFQ-HC-00197) 2025-12-15; [esbd:FY2026-RFP-H-00181](https://www.txsmartbuy.gov/esbd/FY2026-RFP-H-00181) 2025-12-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-16 to 2026-01-12; plus lab/corpus_extra/w4us-tx-esbd-utsw.jsonl (29 tenders). Thresholds: lab/bench.py, top of file.
