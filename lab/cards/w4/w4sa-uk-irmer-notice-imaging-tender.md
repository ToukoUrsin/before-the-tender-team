# PARTIAL: England: radiation regulator serves an improvement notice on an NHS trust's imaging, nuclear medicine or radiotherapy service -> imaging or radiotherapy tender from the trust

**Idea.** A regulator's notice with a compliance deadline on a radiology, nuclear medicine or radiotherapy department could push the trust to buy equipment, quality-assurance or dose-management systems.
**Rule.** If CQC serves an IR(ME)R enforcement notice on an NHS trust, expect a call for tenders, prior notice or market engagement from that trust for imaging, nuclear medicine or radiotherapy equipment or services within 365 days.
**Kind of demand.** not stated. **Join.** same organisation plus the rule. **Source.** Care Quality Commission, IR(ME)R enforcement notice pages (improvement and prohibition notices under the Ionising Radiation (Medical Exposure) Regulations)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.34 (95% interval 0.53 to 3.38) over a baseline of 16%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.07 (95% interval 0.70 to 6.16) over a baseline of 9.7%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-08-24: before 27% (7 of 26), after 9.1% (1 of 11))

| | |
|---|---|
| Signals | 43 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 8 of 37 (95% interval 11% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 22%; n=37) |
| Baseline 2: matched organisations without the signal | 9.7% (47 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 1.34 (95% interval 0.53 to 3.38) |
| Lift over matched organisations | 2.07 (95% interval 0.70 to 6.16) |
| Lead time (signal to tender) | median 32.5 days; middle half 26.2 to 109.8; 62% at least 30 days ahead (n=8) |
| Real tenders in scope | 66; caught 12 (18%); missed 54 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 39 | 15% (6) | 12% (8 of 66) | 1.59 |
| balanced | 365 | 37 | 22% (8) | 18% (12 of 66) | 1.34 |
| wide | 730 | 33 | 36% (12) | 44% (29 of 66) | 1.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 11% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.34 (95% interval 0.53 to 3.38) over a baseline of 16%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.07 (95% interval 0.70 to 6.16) over a baseline of 9.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 43 of 43 dates are estimates; scored 120 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-24: before 27% (7 of 26), after 9.1% (1 of 11)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 43. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-24: before 27% (7 of 26), after 9.1% (1 of 11). Does not hold.

## Organisations
- 38 organisations in the signals, 38 found as buyers in the corpus (37 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-24: Guy's and St Thomas's NHS Foundation Trust, Improvement Notice; Guy's Cancer Centre: An improvement notice was issued to the employer under Section 21 of the Health and Safety at Work etc. Act 1974 following an announced inspection that took place on 22 April 2021.. [source](https://www.cqc.org.uk/guidance-providers/ionising-radiation/enforcing-irmer/irmer-enforcement-notice-compliance-guys-and-st-thomass-nhs-foundation-trust-april-2021)  
  **Predicted** If CQC serves an IR(ME)R enforcement notice on an NHS trust, expect a call for tenders, prior notice or market engagement from that trust for imaging, nuclear medicine or radiotherapy equipment or services within 365 days. Window closes 2022-08-24.  
  **Happened** 2021-09-24, 31 days later: Guy's and St Thomas' NHS Foundation Trust, Interventional Radiology Managed Service. [cf:b9af9f56-7092-4cc8-a434-c4c8a59c0bde](https://www.contractsfinder.service.gov.uk/Notice/b9af9f56-7092-4cc8-a434-c4c8a59c0bde)
- **Saw** 2023-09-16: University Hospitals of Derby and Burton NHS Foundation Trust, Improvement Notice; Royal Derby Hospital: An Improvement Notice was issued to the employer under Section 21 of the Health and Safety at Work etc. Act 1974 following a planned comprehensive inspection of the Nuclear Medicine service. This identified concerns around the quality assurance of controlled. [source](https://www.cqc.org.uk/page/irmer-enforcement-notice-compliance-university-hospitals-derby-and-burton-nhs-foundation-trust)  
  **Predicted** If CQC serves an IR(ME)R enforcement notice on an NHS trust, expect a call for tenders, prior notice or market engagement from that trust for imaging, nuclear medicine or radiotherapy equipment or services within 365 days. Window closes 2024-09-15.  
  **Happened** 2023-10-10, 24 days later: University Hospitals of Derby and Burton NHS Foundation Trust, CA12973 - Sir Robert Peel Hospital - Community Diagnostics Centre. [cf:ec5f7fa2-1c31-460b-b037-e656d86a3d86](https://www.contractsfinder.service.gov.uk/Notice/ec5f7fa2-1c31-460b-b037-e656d86a3d86)
- **Saw** 2023-11-01: York and Scarborough Teaching Hospitals NHS Foundation Trust, Improvement Notice; The York Hospital: An Improvement Notice was issued to the employer under Section 21 of the Health and Safety at Work etc. Act 1974 following an inspection of the Computerised Tomography (CT) scanning department. This identified concerns around the quality of written procedures a. [source](https://www.cqc.org.uk/page/irmer-enforcement-notice-compliance-york-and-scarborough-teaching-hospitals-nhs-foundation)  
  **Predicted** If CQC serves an IR(ME)R enforcement notice on an NHS trust, expect a call for tenders, prior notice or market engagement from that trust for imaging, nuclear medicine or radiotherapy equipment or services within 365 days. Window closes 2024-10-31.  
  **Happened** 2024-01-16, 76 days later: York and Scarborough Teaching Hospital NHS Foundation Trust, Radiation Protection & Medical Physics service. [cf:c1e65990-9d1d-4d90-9d1c-f728d826d92a](https://www.contractsfinder.service.gov.uk/Notice/c1e65990-9d1d-4d90-9d1c-f728d826d92a)
- **Saw** 2023-12-19: University Hospitals North Midlands NHS Foundation Trust, Improvement Notice; Royal Stoke University Hospital: An Improvement Notice was issued to the employer under Section 21 of the Health and Safety at Work etc. Act 1974 following a planned comprehensive inspection of the brachytherapy service. This identified concerns around the quality assurance proce. [source](https://www.cqc.org.uk/page/irmer-enforcement-notice-compliance-university-hospitals-north-midlands-nhs-foundation-trust)  
  **Predicted** If CQC serves an IR(ME)R enforcement notice on an NHS trust, expect a call for tenders, prior notice or market engagement from that trust for imaging, nuclear medicine or radiotherapy equipment or services within 365 days. Window closes 2024-12-18.  
  **Happened** 2024-01-08, 20 days later: University Hospitals of North Midlands NHS Trust, The Supply of Sterile X-Ray Detectable Swabs. [cf:f251783d-888a-4825-adda-f1a9cfd6fdad](https://www.contractsfinder.service.gov.uk/Notice/f251783d-888a-4825-adda-f1a9cfd6fdad)
- **Saw** 2024-06-25: Countess of Chester Hospitals NHS Foundation Trust, Improvement Notice; Countess of Chester Hospital: Description: An Improvement Notice was issued to the employer under Section 21 of the Health and Safety at Work etc. Act 1974 following an inspection of the nuclear medicine department. This identified concerns around completeness of quality assuranc. [source](https://www.cqc.org.uk/page/irmer-enforcement-notice-compliance-countess-chester-hospitals-nhs-foundation-trust-february)  
  **Predicted** If CQC serves an IR(ME)R enforcement notice on an NHS trust, expect a call for tenders, prior notice or market engagement from that trust for imaging, nuclear medicine or radiotherapy equipment or services within 365 days. Window closes 2025-06-25.  
  **Happened** 2025-01-22, 211 days later: Countess of Chester Hospital NHS Foundation Trust, National Framework Agreement for Radiology Capacity Solutions (PSR). [cf:a1c91c4c-10aa-4f78-b96f-b46d5f21205f](https://www.contractsfinder.service.gov.uk/Notice/a1c91c4c-10aa-4f78-b96f-b46d5f21205f)

Signals with no tender (false alarms): 2021-09-25 Barts Health NHS Trust; 2023-03-09 Gloucestershire Hospitals NHS Foundation Trust; 2024-08-24 Mid and South Essex NHS Foundation Trust.
Tenders with no signal (misses): [FTS-103268-2026](https://www.find-tender.service.gov.uk/Notice/103268-2026) 2026-10-30; [FTS-102664-2026](https://www.find-tender.service.gov.uk/Notice/102664-2026) 2026-10-29; [FTS-102103-2026](https://www.find-tender.service.gov.uk/Notice/102103-2026) 2026-10-28.

## Earlier claim
- {"where": "wave 4 brief (inspectorate orders with a deadline: radiation); not measured before", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": null, "text": "new in wave 4"}

Corpus: 4,720,359 notices (2,120,847 calls), 2017-01-01 to 2026-11-27; plus lab/corpus_extra/w4sa-audits-uk-nhs-trust-cf-fts.jsonl (33114 tenders). Thresholds: lab/bench.py, top of file.
