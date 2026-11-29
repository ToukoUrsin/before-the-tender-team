# PARTIAL: Zambia: line of the published procurement plan, then the tender on that plan line

**Idea.** Every Zambian procuring entity publishes its yearly procurement plan in the national e-GP system; each tender in that system hangs on a plan line, and the open data carries the line reference and description.
**Rule.** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description), expect a tender of that entity on that plan line within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ZPPA e-GP system, published annual procurement plans 2026 (one xls file per procuring entity)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (1170 of 3618 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.05) over a baseline of 84%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (19% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 19637 in the file, 18961 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 1987 of 18961 (95% interval 10% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 84% (organisation level; after the signal: 87%; n=17512) |
| Baseline 2: matched organisations without the signal | 82% (301 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.05 (95% interval 1.04 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1170 of 3618 codes ever seen in a notice |
| Lead time (signal to tender) | median 32.0 days; middle half 16.0 to 65.0; 53% at least 30 days ahead (n=1987) |
| Real tenders in scope | 7982; caught 4163 (52%); missed 3819 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 19637 | 7.4% (1453) | 32% (2549 of 7982) | 1.02 |
| balanced | 90 | 18961 | 10% (1987) | 52% (4163 of 7982) | 1.04 |
| wide | 120 | 12436 | 16% (1991) | 80% (6415 of 7982) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 18961 scoreable signals (need 30)
- PASS **hit rate**: 10%, 95% interval 10% to 11% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1170 of 3618 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.05) over a baseline of 84%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 19% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 11% (1487 of 13421), after 9.0% (500 of 5540)

## Leakage
- Signals with any linked tender: 3618. Tender on or before the signal (and none after): 703. Same procedure as the signal: 0. Share not ahead: 19%.
- Hits inside 7 days: 188 (9.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3618; already in a notice on or before the signal date: 1170; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-30: before 11% (1487 of 13421), after 9.0% (500 of 5540). Holds.

## Organisations
- 432 organisations in the signals, 387 found as buyers in the corpus (381 exact name, 1 by name inside name, 5 by key words, 0 by national id); 45 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-12: Vubwi District Health Office, Plan line VDHO/10/26: Purchase drugs and medical supplies (Simplified Bidding) (ZM-PLAN-0A43F8437AB727). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15493&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description), expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-12.  
  **Happened** 2026-02-13, 32 days later: Vubwi District Health Office, TENDER FOR THE SUPPLY AND DELIVERY OF ANTI - RABIES VACCINES. [zppa:ocds-23g63a01-23552736](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23552736)
- **Saw** 2026-01-13: NCHELENGE DISTRICT HOSPITAL, Plan line 9: DRUGS AND PHARMACEUTICAL PRODUCTS (Simplified Bidding) (ZM-PLAN-A48DDA9DA6EFD2). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15648&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description), expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-13.  
  **Happened** 2026-01-29, 16 days later: NCHELENGE DISTRICT HOSPITAL, TENDER FOR PROCUREMENT DRUGS AND PHARMACEUTICAL PRODUCTS. [zppa:ocds-23g63a01-23140145](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23140145)
- **Saw** 2026-01-27: St Luke's Nursing School - Mpanshya, Plan line St lukes 7: Various Food Stuffs (Simplified Bidding) (ZM-PLAN-6EBCEF0B28C34C). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16452&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description), expect a tender of that entity on that plan line within 90 days. Window closes 2026-04-27.  
  **Happened** 2026-02-03, 7 days later: St Luke's Nursing School - Mpanshya, Tender for supply and delivery of various food items. [zppa:ocds-23g63a01-23247395](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23247395)
- **Saw** 2026-02-02: Water Resources Management Authority, Plan line WARMA0057: Review of Human Resource and ICT Policies (Simplified Bidding) (ZM-PLAN-E26BDF87D33BAB). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16900&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description), expect a tender of that entity on that plan line within 90 days. Window closes 2026-05-03.  
  **Happened** 2026-04-24, 81 days later: Water Resources Management Authority, Tender for the Designing for policy document. [zppa:ocds-23g63a01-25653236](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=25653236)
- **Saw** 2026-02-03: National Institute for Scientific and Industrial Resarch, Plan line 0: Animal Tracker (METS) (Simplified Bidding) (ZM-PLAN-289C4025FE8D77). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16944&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries a line (reference number and description), expect a tender of that entity on that plan line within 90 days. Window closes 2026-05-04.  
  **Happened** 2026-04-09, 65 days later: National Institute for Scientific and Industrial Resarch, TENDER FOR THE SUPPLY AND DELIVERY OF ICT EQUIPMENTS FOR ANIMAL TRACKING. [zppa:ocds-23g63a01-25205844](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=25205844)

Signals with no tender (false alarms): 2026-01-07 Civil Aviation Authority (ZM-PLAN-A08D41CE1F4CB5); 2026-01-15 Kalumbila Town Council (ZM-PLAN-29AB50049F30B6); 2026-01-30 Levy Mwanawasa University Teaching Hospital (ZM-PLAN-D72A40EFD10168).
Tenders with no signal (misses): [zppa:ocds-23g63a01-26775007](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26775007) 2026-05-29; [zppa:ocds-23g63a01-26779544](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26779544) 2026-05-29; [zppa:ocds-23g63a01-26784557](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26784557) 2026-05-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-01 to 2026-05-29; plus lab/corpus_extra/w4ca-zm-zppa-plan.jsonl (91440 tenders). Thresholds: lab/bench.py, top of file.
