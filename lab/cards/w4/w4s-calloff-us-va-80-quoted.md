# PARTIAL: USA (Veterans Affairs): orders under a framework contract reach 80% of its ceiling early (the new notice quotes the old contract number)

**Idea.** Every order under a US federal framework contract (IDIQ or blanket purchase agreement) is published with its date and amount. Add them up: when the total reaches 80% of the stated ceiling more than 6 months before the ordering period ends, the buyer may have to re-compete early.
**Rule.** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a solicitation that quotes the old contract number within 12 months.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** USAspending.gov award data archive (FPDS contract actions), Department of Veterans Affairs, fiscal years 2018 to 2026; public domain

**Verdict: PARTIAL.** fails: hit rate (0.3%, 95% interval 0.1% to 0.6% (lower end must reach 10%)); fails: the code is not in tenders before the signal (4 of 37 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3180 in the file, 2772 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.3%: 8 of 2772 (95% interval 0.1% to 0.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 98%; n=2772) |
| Baseline 2: matched organisations without the signal | 69% (20 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.41 (95% interval 1.38 to 1.45) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 72 of 163 codes ever seen in a notice |
| Lead time (signal to tender) | median 289.0 days; middle half 256.0 to 306.8; 100% at least 30 days ahead (n=8) |
| Real tenders in scope | 69525; caught 9 (0.0%); missed 69516 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3021 | 0% (0) | 0% (0 of 69525) | 1.00 |
| balanced | 365 | 2772 | 0.3% (8) | 0.0% (9 of 69525) | 1.00 |
| wide | 540 | 2486 | 0.4% (11) | 0.0% (23 of 69525) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2772 scoreable signals (need 30)
- FAIL **hit rate**: 0.3%, 95% interval 0.1% to 0.6% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 4 of 37 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 289.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-12: before 0.2% (4 of 1941), after 0.5% (4 of 831)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 11%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 163; already in a notice on or before the signal date: 72; only ever in awards, direct awards or prior notices (no call): 126.

## Out of time
- cut 2024-06-12: before 0.2% (4 of 1941), after 0.5% (4 of 831). Holds.

## Organisations
- 50 organisations in the signals, 50 found as buyers in the corpus (45 exact name, 5 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-01: US Department of Veterans Affairs contracting office 36C250, IDC 36C25018D0184 (LAB COURIER SERVICES FOR RLRVAMC, INDIANAPOLIS, IN - BASE YEAR): orders reached 100% of the ceiling of USD 1,413,041 with order 36C25022N0020 of 2021-10-01; ordering period ends 2022-09-30 (36C25018D0184). [source](https://www.usaspending.gov/award/CONT_IDV_36C25018D0184_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a solicitation that quotes the old contract number within 12 months. Window closes 2022-10-01.  
  **Happened** 2022-07-28, 300 days later: US Department of Veterans Affairs contracting office 36C250, R602--VHI Lab Courier Services. [sam:f93d45645d2247e29efa55555edce417](https://sam.gov/opp/f93d45645d2247e29efa55555edce417/view)
- **Saw** 2022-06-14: US Department of Veterans Affairs contracting office 36C262, IDC 36C26218D0119 (FURNITURE AND EQUIPMENT RELOCATION AND INSTALLATION): orders reached 83% of the ceiling of USD 3,000,000 with order 36C26222N0599 of 2022-06-13; ordering period ends 2023-06-30 (36C26218D0119). [source](https://www.usaspending.gov/award/CONT_IDV_36C26218D0119_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a solicitation that quotes the old contract number within 12 months. Window closes 2023-06-14.  
  **Happened** 2023-02-16, 247 days later: US Department of Veterans Affairs contracting office 36C262, V999--Furniture Moving, Install, and Relocation Services. [sam:ea58fab068104a1f8898b55038f7f542](https://sam.gov/opp/ea58fab068104a1f8898b55038f7f542/view)
- **Saw** 2024-10-01: US Department of Veterans Affairs contracting office 36C786, IDC 36C78621D0031 (INSCRIPTIONS ON-SITE FOR RIVERSIDE NC): orders reached 100% of the ceiling of USD 1,438,464 with order 36C78625N0015 of 2024-10-01; ordering period ends 2025-09-30 (36C78621D0031). [source](https://www.usaspending.gov/award/CONT_IDV_36C78621D0031_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a solicitation that quotes the old contract number within 12 months. Window closes 2025-10-01.  
  **Happened** 2025-07-11, 283 days later: US Department of Veterans Affairs contracting office 36C786, L099--On-Site Inscriptions for NCA – Multiple Cemeteries. [sam:91ffb22eaa59423986cb8400b07b7125](https://sam.gov/opp/91ffb22eaa59423986cb8400b07b7125/view)
- **Saw** 2025-08-18: US Department of Veterans Affairs contracting office 36C776, IDC 36C77624D0004 (IDIQ CONTRACT FOR CAPITAL INVESTMENT OPTIONS SUPPORT SERVICES): orders reached 107% of the ceiling of USD 7,000,000 with order 36C77625N0758 of 2025-08-18; ordering period ends 2029-05-22 (36C77624D0004). [source](https://www.usaspending.gov/award/CONT_IDV_36C77624D0004_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a solicitation that quotes the old contract number within 12 months. Window closes 2026-08-18.  
  **Happened** 2026-04-06, 231 days later: US Department of Veterans Affairs contracting office 36C776, R408--FY26 Capital Investment Options Indefinite Delivery / Indefinite Quantity (IDIQ) Contract (CIO IDIQ). (VA-26-00029829). [sam:2afbbe5998804b8695bcc4dd39d57d5d](https://sam.gov/opp/2afbbe5998804b8695bcc4dd39d57d5d/view)
- **Saw** 2025-08-28: US Department of Veterans Affairs contracting office 36C248, IDC 36C24821D0095 (PROVIDE SELF CARE HOTEL FOR VETERANS): orders reached 100% of the ceiling of USD 2,583,267 with order 36C24825N0799 of 2025-08-28; ordering period ends 2026-08-31 (36C24821D0095). [source](https://www.usaspending.gov/award/CONT_IDV_36C24821D0095_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a solicitation that quotes the old contract number within 12 months. Window closes 2026-08-28.  
  **Happened** 2026-07-21, 327 days later: US Department of Veterans Affairs contracting office 36C248, V231--FY26: Self-Care Housing (HAS) AMENDMENT 0002. [sam:f7a80cb4d3b74e0d94b9cbe5cc6a6fbf](https://sam.gov/opp/f7a80cb4d3b74e0d94b9cbe5cc6a6fbf/view)

Signals with no tender (false alarms): 2019-10-01 US Department of Veterans Affairs contracting office 36C242 (36C24218D0013); 2022-06-14 US Department of Veterans Affairs contracting office 36C259 (36C25918A0057); 2024-03-26 US Department of Veterans Affairs contracting office 36C242 (36C24221D0080).
Tenders with no signal (misses): [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:60c9d873b4b54d9e9c96b74e093f16d6](https://sam.gov/opp/60c9d873b4b54d9e9c96b74e093f16d6/view) 2026-11-27; [sam:cd2dc3bddd2947348e4db0b049f17d56](https://sam.gov/opp/cd2dc3bddd2947348e4db0b049f17d56/view) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-10-01 to 2026-11-27; plus lab/corpus_extra/w4s-us-sam-va.jsonl (192060 tenders). Thresholds: lab/bench.py, top of file.
