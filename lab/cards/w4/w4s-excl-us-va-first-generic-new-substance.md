# PARTIAL: USA: FDA approves the first generic of a substance that had no generic in any form; VA solicitation naming it

**Idea.** When the US drug regulator approves the first generic or biosimilar of a substance, the brand loses its exclusivity. A public buyer of drugs should then open the purchase to competition and name the substance in a call.
**Rule.** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** FDA First Generic Drug Approvals (one page per year, 2019 to 2026) and FDA Biosimilar Product Information

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 7.3% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.12 (95% interval 0.62 to 2.00) over a baseline of 9.8%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 237 in the file, 191 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 21 of 191 (95% interval 7.3% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 11%; n=191) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 1.12 (95% interval 0.62 to 2.00) |
| Lift over matched organisations | 43.00 (95% interval 2.62 to 704.83) |
| Lead time (signal to tender) | median 185.0 days; middle half 123.0 to 281.0; 100% at least 30 days ahead (n=21) |
| Real tenders in scope | 106431; caught 29 (0.0%); missed 106402 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the VA solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 204 | 11% (22) | 0.0% (25 of 106431) | 1.30 |
| balanced | 540 | 191 | 11% (21) | 0.0% (29 of 106431) | 1.12 |
| wide | 730 | 166 | 14% (24) | 0.0% (44 of 106431) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 191 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 7.3% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.62 to 2.00) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 43.00 (95% interval 2.62 to 704.83) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 12 of 237 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 185.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-16: before 10% (14 of 134), after 12% (7 of 57)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 12. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-16: before 10% (14 of 134), after 12% (7 of 57). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-02: US Department of Veterans Affairs, FDA approved the first generic of Velcade (Bortezomib) for Injection: Bortezomib for Injection , 3.5 mg per vial (Single-Dose Vial) (ANDA 213823, Baxter Healthcare Corporation) on 2022-05-02. Earlier generics of the same substance in other forms: 0. (ANDA213823). [source](https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2022-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2023-10-24.  
  **Happened** 2022-11-03, 185 days later: US Department of Veterans Affairs, 6505--Bortezomib Injection (VA-23-00008160). [sam:446dee2330ad4e2fab2fbc629f6d4aa0](https://sam.gov/opp/446dee2330ad4e2fab2fbc629f6d4aa0/view)
- **Saw** 2022-09-19: US Department of Veterans Affairs, FDA approved the first generic of Byvalson (Nebivolol and Valsartan) Tablets: Vyduo (Nebivolol and Valsartan) Tablets , 5 mg/80 mg (ANDA 210596, Prinston Pharmaceutical Inc.) on 2022-09-19. Earlier generics of the same substance in other forms: 0. (ANDA210596). [source](https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2022-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2024-03-12.  
  **Happened** 2023-06-27, 281 days later: US Department of Veterans Affairs, 6505--760-23-2-050-0769 -Leavenworth CMOP 13 PHARMACEUTICALS -(VA-23-00059006). [sam:25479b507d164b5abf8eb148b3d9c06c](https://sam.gov/opp/25479b507d164b5abf8eb148b3d9c06c/view)
- **Saw** 2023-09-07: US Department of Veterans Affairs, FDA approved the first biosimilar of Tysabri (natalizumab): Tyruko (natalizumab-sztn), in August 2023 (the list gives the month; dated at its last day). (BIOSIMILAR:NATALIZUMAB). [source](https://www.fda.gov/drugs/biosimilars/biosimilar-product-information)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2025-02-28.  
  **Happened** 2024-08-06, 334 days later: US Department of Veterans Affairs, 6505--Compounded Chemotherapy. [sam:9ca9629911874ef39b9c4685f8e4f916](https://sam.gov/opp/9ca9629911874ef39b9c4685f8e4f916/view)
- **Saw** 2024-04-05: US Department of Veterans Affairs, FDA approved the first generic of Halaven Injection: Eribulin Mesylate Injection (ANDA 218047, Gland Pharma Limited) on 2024-04-05. Earlier generics of the same substance in other forms: 0. (ANDA218047). [source](https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2024-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2025-09-27.  
  **Happened** 2024-08-06, 123 days later: US Department of Veterans Affairs, 6505--Compounded Chemotherapy. [sam:9ca9629911874ef39b9c4685f8e4f916](https://sam.gov/opp/9ca9629911874ef39b9c4685f8e4f916/view)
- **Saw** 2024-06-07: US Department of Veterans Affairs, FDA approved the first biosimilar of Soliris (eculizumab): Bkemv (eculizumab-aeeb), in May 2024 (the list gives the month; dated at its last day). (BIOSIMILAR:ECULIZUMAB). [source](https://www.fda.gov/drugs/biosimilars/biosimilar-product-information)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2025-11-29.  
  **Happened** 2024-08-06, 60 days later: US Department of Veterans Affairs, 6505--Compounded Chemotherapy. [sam:9ca9629911874ef39b9c4685f8e4f916](https://sam.gov/opp/9ca9629911874ef39b9c4685f8e4f916/view)

Signals with no tender (false alarms): 2019-12-27 US Department of Veterans Affairs (ANDA209446); 2021-04-06 US Department of Veterans Affairs (ANDA211224); 2023-05-03 US Department of Veterans Affairs (ANDA216435).
Tenders with no signal (misses): [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:48ea5ad1ed97445e8cdad1b14dd65a70](https://sam.gov/opp/48ea5ad1ed97445e8cdad1b14dd65a70/view) 2026-11-27; [sam:24170e7d51ca4cf39f963b79d85a2541](https://sam.gov/opp/24170e7d51ca4cf39f963b79d85a2541/view) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-10-01 to 2026-11-27; plus lab/corpus_extra/w4s-us-sam-va-substances.jsonl (106847 tenders). Thresholds: lab/bench.py, top of file.
