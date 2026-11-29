# PROVEN: United States (Texas): state registration of a renovation job of USD 500,000 to 5 million by a public academic or state health buyer that tenders its building work on the state bid board, then its tender

**Idea.** A renovation is registered in the Texas building-work register when the drawings are done, shortly before the builder is tendered; new buildings are registered after their design and construction-manager tenders, so they are left out.
**Rule.** If one of seven Texas public health buyers that tender building work on the state bid board registers a renovation job of USD 500,000 to 5 million in the TABS register, expect its construction tender naming the same room or unit within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Texas Department of Licensing and Regulation, TABS project register (public search)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 119 in the file, 70 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 15 of 70 (95% interval 13% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.6% (organisation level; after the signal: 21%; n=70) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 2.2% |
| Lift over random days | 16.32 (95% interval 2.11 to 126.15) |
| Lift over matched organisations | 31.00 (95% interval 1.89 to 508.22) |
| Lead time (signal to tender) | median 88.0 days; middle half 52.0 to 119.0; 93% at least 30 days ahead (n=15) |
| Real tenders in scope | 3237; caught 15 (0.5%); missed 3222 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 79 | 18% (14) | 0.4% (14 of 3237) | 17.79 |
| balanced | 365 | 70 | 21% (15) | 0.5% (15 of 3237) | 16.32 |
| wide | 540 | 60 | 22% (13) | 0.5% (15 of 3237) | 19.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 70 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 13% to 32% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 16.32 (95% interval 2.11 to 126.15) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.89 to 508.22) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-02: before 16% (8 of 49), after 33% (7 of 21)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-02: before 16% (8 of 49), after 33% (7 of 21). Holds.

## Organisations
- 7 organisations in the signals, 7 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-08: UT Southwestern Medical Center Dallas, 704171 - HQ5 and HQ9 Women's Clinic | Professional Office Building 2 | $3,500,000 | Renovation/Alteration | The project consists of work on two floors in building HQ, level HQ5 and HQ9, and will repurpose approximately 14,300 sf of existing offices and outdated clinic (TABS2024011192). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024011192)  
  **Predicted** If one of seven Texas public health buyers that tender building work on the state bid board registers a renovation job of USD 500,000 to 5 million in the TABS register, expect its construction tender naming the same room or unit within 365 days. Window closes 2025-02-07.  
  **Happened** 2024-05-06, 88 days later: UT Southwestern Medical Center Dallas, HQ5 & HQ9 Clinic Renovations. [esbd:FY2024-RFP-HC-00106](https://www.txsmartbuy.gov/esbd/FY2024-RFP-HC-00106)
- **Saw** 2024-05-28: UT Southwestern Medical Center Dallas, 731363 - Y7.208 and 216 Lab Renovation | Cecil H. and Ida Green Biomedical Research Building | $1,800,000 | Renovation/Alteration | Renovate 2,480 sf of an existing laboratory space into new general laboratories and Tissue Culture Rooms. (TABS2024019446). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024019446)  
  **Predicted** If one of seven Texas public health buyers that tender building work on the state bid board registers a renovation job of USD 500,000 to 5 million in the TABS register, expect its construction tender naming the same room or unit within 365 days. Window closes 2025-05-28.  
  **Happened** 2024-10-08, 133 days later: UT Southwestern Medical Center Dallas, Y7 Lab Renovations. [esbd:FY2025-RFP-HC-00129](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00129)
- **Saw** 2025-05-07: UT Southwestern Medical Center Dallas, WA1.722 UTSW MRI Replacement | Outpatient Building | $1,400,000 | Renovation/Alteration | 3T MRI Replacement in Medical Office Building (TABS2025018500). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025018500)  
  **Predicted** If one of seven Texas public health buyers that tender building work on the state bid board registers a renovation job of USD 500,000 to 5 million in the TABS register, expect its construction tender naming the same room or unit within 365 days. Window closes 2026-05-07.  
  **Happened** 2025-09-02, 118 days later: UT Southwestern Medical Center Dallas, WA1.722 3T MRI Replacement. [esbd:FY2025-RFP-HC-00175](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00175)
- **Saw** 2025-06-02: Texas A&M University Health Science Center, Texas A&M Round Rock Library Interior Partial Renovation | Texas A&M Health Science Center Round Rock | $1,300,000 | Renovation/Alteration | THIS PROJECT INVOLVES PARTIAL INTERIOR RENOVATION OF AN EXISTING (4) STORY BUILDING. INTERIOR TENANT IMPROVEMENTS SCOPE OF WORK ON PARTIAL LEVEL 3 ONLY. (TABS2025020326). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025020326)  
  **Predicted** If one of seven Texas public health buyers that tender building work on the state bid board registers a renovation job of USD 500,000 to 5 million in the TABS register, expect its construction tender naming the same room or unit within 365 days. Window closes 2026-06-02.  
  **Happened** 2025-07-17, 45 days later: Texas A&M University Health Science Center, SSC HSCRR-25-0002 HSC Round Rock Library Refresh. [esbd:SSC_HSCRR-25-0002](https://www.txsmartbuy.gov/esbd/SSC_HSCRR-25-0002)
- **Saw** 2025-08-26: UT Southwestern Medical Center Dallas, Infectious Diseases (HQ3), Prostate Clinic (WC9) | UT Southwestern Medical Center | $1,800,000 | Renovation/Alteration | PROJECT INCLUDES 3,396 SF DEMO AND BUILD-BACK ON HQ 3RD FLOOR FOR CLINIC SPACE, AND 657 SF RENOVATION ON WC 9TH FLOOR. (TABS2025026783). [source](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025026783)  
  **Predicted** If one of seven Texas public health buyers that tender building work on the state bid board registers a renovation job of USD 500,000 to 5 million in the TABS register, expect its construction tender naming the same room or unit within 365 days. Window closes 2026-08-26.  
  **Happened** 2025-10-01, 36 days later: UT Southwestern Medical Center Dallas, HQ3 & WC9 Clinic Renovations. [esbd:FY2026-RFP-HC-00180](https://www.txsmartbuy.gov/esbd/FY2026-RFP-HC-00180)

Signals with no tender (false alarms): 2022-09-08 UT Southwestern Medical Center Dallas (TABS2023000485); 2023-07-05 UT Southwestern Medical Center Dallas (TABS2023022888); 2024-05-28 UT Southwestern Medical Center Dallas (TABS2024019452).
Tenders with no signal (misses): [esbd:HHS0018231](https://www.txsmartbuy.gov/esbd/HHS0018231) 2026-11-25; [esbd:HHS0018192](https://www.txsmartbuy.gov/esbd/HHS0018192) 2026-11-23; [esbd:HHS0018233](https://www.txsmartbuy.gov/esbd/HHS0018233) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-09-01 to 2026-11-25; plus lab/corpus_extra/w4us-tx-esbd-health-pool.jsonl (3391 tenders). Thresholds: lab/bench.py, top of file.
