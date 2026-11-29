# PARTIAL: Zambia: plan line not tendered last year, then the tender on that plan line

**Idea.** Every Zambian procuring entity publishes its yearly procurement plan in the national e-GP system; each tender hangs on a plan line. Lines that repeat a line tendered in 2025 are left out.
**Rule.** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description) that was not tendered in 2025, expect a tender of that entity on that plan line within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ZPPA e-GP system, published annual procurement plans 2026 (one xls file per procuring entity)

**Verdict: PARTIAL.** fails: hit rate (9.4%, 95% interval 9.0% to 9.8% (lower end must reach 10%))

| | |
|---|---|
| Signals | 18556 in the file, 17945 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.4%: 1687 of 17945 (95% interval 9.0% to 9.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 83% (organisation level; after the signal: 86%; n=16517) |
| Baseline 2: matched organisations without the signal | 82% (301 control organisations) |
| Same organisations, same length of time just before the signal | 85% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.05 (95% interval 1.04 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 89 of 2537 codes ever seen in a notice |
| Lead time (signal to tender) | median 33.0 days; middle half 16.5 to 67.0; 54% at least 30 days ahead (n=1687) |
| Real tenders in scope | 7982; caught 3313 (42%); missed 4669 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 18556 | 6.5% (1214) | 26% (2078 of 7982) | 1.02 |
| balanced | 90 | 17945 | 9.4% (1687) | 42% (3313 of 7982) | 1.04 |
| wide | 120 | 11736 | 15% (1719) | 63% (5068 of 7982) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 17945 scoreable signals (need 30)
- FAIL **hit rate**: 9.4%, 95% interval 9.0% to 9.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 89 of 2537 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.05) over a baseline of 83%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 10% (1278 of 12682), after 7.8% (409 of 5263)

## Leakage
- Signals with any linked tender: 2537. Tender on or before the signal (and none after): 50. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 150 (8.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2537; already in a notice on or before the signal date: 89; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-30: before 10% (1278 of 12682), after 7.8% (409 of 5263). Holds.

## Organisations
- 432 organisations in the signals, 387 found as buyers in the corpus (381 exact name, 1 by name inside name, 5 by key words, 0 by national id); 45 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-09: Ronald Ross General Hospital, Plan line 3: Procurement of Building construction and maintenance (Open Bidding National) (ZM-PLAN-17CECC6ACA6E9E). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15278&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description) that was not tendered in 2025, expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-09.  
  **Happened** 2026-02-11, 33 days later: Ronald Ross General Hospital, Tender for the procurement and supply of painting materials RRGH/PSU/PAINT/02/2026. [zppa:ocds-23g63a01-23505500](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23505500)
- **Saw** 2026-01-16: Lumezi District Health Office, Plan line LDHO/02/26: Purchase of cleaning materials (Simplified Bidding) (ZM-PLAN-FFE5B502CA684E). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15857&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description) that was not tendered in 2025, expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-16.  
  **Happened** 2026-03-24, 67 days later: Lumezi District Health Office, Tender for the supply and delivery of cleaning materials. [zppa:ocds-23g63a01-24847985](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=24847985)
- **Saw** 2026-01-28: Zambia National Building Society, Plan line ZNBS/LBN/01/2026: Supply, delivery, installation and commissioning of an elevator at Head Office () (ZM-PLAN-069ADC71B32EE8). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16587&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description) that was not tendered in 2025, expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-28.  
  **Happened** 2026-04-20, 82 days later: Zambia National Building Society, TENDER FOR THE SUPPLY, DELIVERY, INSTALLATION, CONNECTION, TESTING AND COMMISSIONING OF AN ELEVATOR AT ZAMBIA NATIONAL BUILDING SOCIETY (ZNBS) HEAD OFFICE - ZNBS/LB/01/2026. [zppa:ocds-23g63a01-25461911](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=25461911)
- **Saw** 2026-01-30: Ministry of Home Affairs, Plan line NA: Procurement of Stationery - HRA (Simplified Bidding) (ZM-PLAN-A409C1460C9A82). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16761&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description) that was not tendered in 2025, expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-30.  
  **Happened** 2026-02-06, 7 days later: Ministry of Home Affairs, TENDER FOR THE SUPPLY AND DELIVERY OF STATIONERY. [zppa:ocds-23g63a01-23358870](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23358870)
- **Saw** 2026-02-02: Zambia Agency for Persons with Disabilities, Plan line ZAPD/PS/19/26: Procurement of Cleaning Materials (Simplified Bidding) (ZM-PLAN-E67A0662909A80). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16926&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description) that was not tendered in 2025, expect a tender of that entity on that plan line within 90 days. Window closes 2026-05-03.  
  **Happened** 2026-02-18, 16 days later: Zambia Agency for Persons with Disabilities, TENDER FOR THE PURCHASE OF OFFICE CLEANING MATERIALS – FIRST QUARTER 2026. [zppa:ocds-23g63a01-23711981](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23711981)

Signals with no tender (false alarms): 2026-01-07 Civil Aviation Authority (ZM-PLAN-F658FA2422D213); 2026-01-15 Ministry of Finance and National Planning (ZM-PLAN-AC5E36646C6352); 2026-01-30 MONZE DISTRICT HEALTH OFFICE (ZM-PLAN-6208AB50AA8408).
Tenders with no signal (misses): [zppa:ocds-23g63a01-26775007](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26775007) 2026-05-29; [zppa:ocds-23g63a01-26779544](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26779544) 2026-05-29; [zppa:ocds-23g63a01-26784557](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26784557) 2026-05-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-05-29; plus lab/corpus_extra/w4ca-zm-zppa-plan-new.jsonl (91440 tenders). Thresholds: lab/bench.py, top of file.
