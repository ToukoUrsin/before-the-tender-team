# DEAD: USA: FDA approves the first generic or biosimilar of a substance; VA solicitation naming it

**Idea.** When the US drug regulator approves the first generic or biosimilar of a substance, the brand loses its exclusivity. A public buyer of drugs should then open the purchase to competition and name the substance in a call.
**Rule.** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** FDA First Generic Drug Approvals (one page per year, 2019 to 2026) and FDA Biosimilar Product Information

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.70 to 1.41, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 357 in the file, 296 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 51 of 296 (95% interval 13% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 17%; n=296) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 0.99 (95% interval 0.70 to 1.41) |
| Lift over matched organisations | 103.00 (95% interval 6.39 to 1661.31) |
| Lead time (signal to tender) | median 194.0 days; middle half 96.5 to 292.5; 96% at least 30 days ahead (n=51) |
| Real tenders in scope | 106782; caught 121 (0.1%); missed 106661 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the VA solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 316 | 16% (51) | 0.1% (98 of 106782) | 1.18 |
| balanced | 540 | 296 | 17% (51) | 0.1% (121 of 106782) | 0.99 |
| wide | 730 | 262 | 21% (55) | 0.1% (161 of 106782) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 296 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 13% to 22% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.70 to 1.41) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 103.00 (95% interval 6.39 to 1661.31) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 12 of 357 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 194.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-27: before 17% (35 of 207), after 18% (16 of 89)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 12. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-27: before 17% (35 of 207), after 18% (16 of 89). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-03-03: US Department of Veterans Affairs, FDA approved the first generic of Riomet (Metformin Hydrochloride) Oral Solution , 500 mg/5 mL: Metformin Hydrochloride Oral Solution , 500 mg/5 mL (ANDA 211309, Saptalis Pharmaceuticals LLC) on 2020-03-03. Earlier generics of the same substance in other forms: 82. (ANDA211309). [source](https://web.archive.org/web/20221207072424/https://www.fda.gov/drugs/first-generic-drug-approvals/2020-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2021-08-25.  
  **Happened** 2020-06-01, 90 days later: US Department of Veterans Affairs, 6505--762-20-3-040-1771 -2 Pharmaceuticals- Tucson CMOP. [sam:3572b0d8ff12433692b95e93cf4136a1](https://sam.gov/opp/3572b0d8ff12433692b95e93cf4136a1/view)
- **Saw** 2020-09-09: US Department of Veterans Affairs, FDA approved the first generic of Nascobal (Cyanocobalamin) Nasal Spray , 500 mcg per spray: Cyanocobalamin Nasal Spray , 500 mcg per spray (ANDA 212458, Perrigo UK FINCO Limited Partnership) on 2020-09-09. Earlier generics of the same substance in other forms: 14. (ANDA212458). [source](https://web.archive.org/web/20221207072424/https://www.fda.gov/drugs/first-generic-drug-approvals/2020-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2022-03-03.  
  **Happened** 2021-09-07, 363 days later: US Department of Veterans Affairs, 6505--Compounded Chemotherapy Drugs. [sam:040a424488b64debbe62bc32d5ad8612](https://sam.gov/opp/040a424488b64debbe62bc32d5ad8612/view)
- **Saw** 2022-09-19: US Department of Veterans Affairs, FDA approved the first generic of Byvalson (Nebivolol and Valsartan) Tablets: Vyduo (Nebivolol and Valsartan) Tablets , 5 mg/80 mg (ANDA 210596, Prinston Pharmaceutical Inc.) on 2022-09-19. Earlier generics of the same substance in other forms: 0. (ANDA210596). [source](https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2022-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2024-03-12.  
  **Happened** 2023-06-27, 281 days later: US Department of Veterans Affairs, 6505--760-23-2-050-0769 -Leavenworth CMOP 13 PHARMACEUTICALS -(VA-23-00059006). [sam:95f07f23cef744cb95eabcd51723c8c0](https://sam.gov/opp/95f07f23cef744cb95eabcd51723c8c0/view)
- **Saw** 2023-01-11: US Department of Veterans Affairs, FDA approved the first generic of Phenylephrine Hydrochloride Ophthalmic Solution: Phenylephrine Hydrochloride Ophthalmic Solution USP , 10 % (ANDA 216496, Mankind Pharma Limited) on 2023-01-11. Earlier generics of the same substance in other forms: 17. (ANDA216496). [source](https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2023-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2024-07-04.  
  **Happened** 2023-07-24, 194 days later: US Department of Veterans Affairs, 6505--VALBHCS Total Parenteral Nutrition. [sam:16b4b73671724feda085a20c4160947e](https://sam.gov/opp/16b4b73671724feda085a20c4160947e/view)
- **Saw** 2024-09-30: US Department of Veterans Affairs, FDA approved the first generic of Slynd: Drospirenone Tablets (ANDA 216936, Lupin Limited) on 2024-09-30. Earlier generics of the same substance in other forms: 0. (ANDA216936). [source](https://www.fda.gov/drugs/drug-and-biologic-approval-and-ind-activity-reports/2024-first-generic-drug-approvals)  
  **Predicted** If FDA approves the first generic or biosimilar of a substance, expect a VA solicitation naming that substance within 540 days. Window closes 2026-03-24.  
  **Happened** 2024-11-13, 44 days later: US Department of Veterans Affairs, 762-25-1-040-0164 -Tucson CMOP DROSPIRENONE -(VA-25-00016553). [sam:0a646069316f4827a77a1451e726e731](https://sam.gov/opp/0a646069316f4827a77a1451e726e731/view)

Signals with no tender (false alarms): 2019-12-27 US Department of Veterans Affairs (ANDA209446); 2021-06-14 US Department of Veterans Affairs (ANDA214196); 2023-06-14 US Department of Veterans Affairs (ANDA215902).
Tenders with no signal (misses): [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:48ea5ad1ed97445e8cdad1b14dd65a70](https://sam.gov/opp/48ea5ad1ed97445e8cdad1b14dd65a70/view) 2026-11-27; [sam:24170e7d51ca4cf39f963b79d85a2541](https://sam.gov/opp/24170e7d51ca4cf39f963b79d85a2541/view) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-10-01 to 2026-11-27; plus lab/corpus_extra/w4s-us-sam-va-substances.jsonl (106847 tenders). Thresholds: lab/bench.py, top of file.
