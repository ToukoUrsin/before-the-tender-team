# PARTIAL: Zambia: open-bidding line of the published procurement plan, then the open tender on that plan line

**Idea.** Every Zambian procuring entity publishes its yearly procurement plan in the national e-GP system; each tender in that system hangs on a plan line, and the open data carries the line reference and description.
**Rule.** If an entity's published 2026 procurement plan on the Zambian e-GP system carries an open-bidding line (reference number and description), expect an open or selective tender of that entity on that plan line within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ZPPA e-GP system, published annual procurement plans 2026 (one xls file per procuring entity)

**Verdict: PARTIAL.** fails: hit rate (5.6%, 95% interval 4.6% to 6.9% (lower end must reach 10%)); fails: the code is not in tenders before the signal (23 of 135 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.85 (95% interval 0.80 to 0.89) over a baseline of 74%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 1671 in the file, 1600 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.6%: 90 of 1600 (95% interval 4.6% to 6.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 74% (organisation level; after the signal: 62%; n=1333) |
| Baseline 2: matched organisations without the signal | 51% (117 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 0.85 (95% interval 0.80 to 0.89) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.14 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 23 of 135 codes ever seen in a notice |
| Lead time (signal to tender) | median 43.0 days; middle half 23.0 to 66.2; 63% at least 30 days ahead (n=90) |
| Real tenders in scope | 152; caught 106 (70%); missed 46 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 1671 | 4.2% (71) | 48% (73 of 152) | 0.96 |
| balanced | 90 | 1600 | 5.6% (90) | 70% (106 of 152) | 0.85 |
| wide | 120 | 1048 | 7.5% (79) | 84% (127 of 152) | 0.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1600 scoreable signals (need 30)
- FAIL **hit rate**: 5.6%, 95% interval 4.6% to 6.9% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 23 of 135 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.85 (95% interval 0.80 to 0.89) over a baseline of 74%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 43.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-30: before 5.9% (69 of 1173), after 4.9% (21 of 427)

## Leakage
- Signals with any linked tender: 135. Tender on or before the signal (and none after): 20. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 9 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 135; already in a notice on or before the signal date: 23; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-01-30: before 5.9% (69 of 1173), after 4.9% (21 of 427). Holds.

## Organisations
- 140 organisations in the signals, 92 found as buyers in the corpus (91 exact name, 1 by name inside name, 0 by key words, 0 by national id); 48 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-12: Northern Province Provincial Administration, Plan line 16: Drilling of Boreholes (Open Bidding National) (ZM-PLAN-0FCF03C3AD07EC). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15488&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries an open-bidding line (reference number and description), expect an open or selective tender of that entity on that plan line within 90 days. Window closes 2026-04-12.  
  **Happened** 2026-04-02, 80 days later: Northern Province Provincial Administration, Tender for Construction of Six (6) Small piped water schemes in selected districts of Northern Province Lot 1 and 2.. [zppa:ocds-23g63a01-25128753](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=25128753)
- **Saw** 2026-01-27: Zambia Revenue Authority, Plan line ZRA/ONB/110/2026: Provission of fumigation and pest control services for a contract period of one year (Open Bidding National) (ZM-PLAN-D52BE599C57005). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16428&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries an open-bidding line (reference number and description), expect an open or selective tender of that entity on that plan line within 90 days. Window closes 2026-04-27.  
  **Happened** 2026-02-19, 23 days later: Zambia Revenue Authority, Tender for the provision of Conveyancing Services for the Acquisition of Title Deeds for Zambia Revenue Authority Properties.. [zppa:ocds-23g63a01-23707975](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=23707975)
- **Saw** 2026-01-28: Examinations Council Of Zambia, Plan line ECZ 41: Procurement of Computer Paper (Open Bidding National) (ZM-PLAN-A49C61FFAA408A). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16601&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries an open-bidding line (reference number and description), expect an open or selective tender of that entity on that plan line within 90 days. Window closes 2026-04-28.  
  **Happened** 2026-03-11, 42 days later: Examinations Council Of Zambia, TENDER FOR THE SUPPLY AND DELIVERY OF COMPUTER PAPER ON A THREE (3) YEARS CONTRACT. [zppa:ocds-23g63a01-24366974](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=24366974)
- **Saw** 2026-02-11: Legal Aid Board, Plan line LABHQ/72/4/1: Purchase of Computers and IT Equipment (Open Bidding National) (ZM-PLAN-D1BA0C988E719C). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=17162&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries an open-bidding line (reference number and description), expect an open or selective tender of that entity on that plan line within 90 days. Window closes 2026-05-12.  
  **Happened** 2026-04-16, 64 days later: Legal Aid Board, Tender for the Supply and Delivery of Laptops Desktops Printers and IT Accessories. [zppa:ocds-23g63a01-25408242](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=25408242)
- **Saw** 2026-02-26: Ikelenge Town Council, Plan line 41: construction of classroom block at mwilombi Primary (Open Bidding National) (ZM-PLAN-E523CA63EA87FC). [source](https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15817&reportType=public)  
  **Predicted** If an entity's published 2026 procurement plan on the Zambian e-GP system carries an open-bidding line (reference number and description), expect an open or selective tender of that entity on that plan line within 90 days. Window closes 2026-05-27.  
  **Happened** 2026-03-04, 6 days later: Ikelenge Town Council, Tender for the Construction 1 X3 Classroom Block at Mwilombi Primary. [zppa:ocds-23g63a01-24224213](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=24224213)

Signals with no tender (false alarms): 2026-01-07 Civil Aviation Authority (ZM-PLAN-7847305B943587); 2026-01-16 Evelyn hone college management board (ZM-PLAN-7050BE912230C9); 2026-01-30 Ministry of Home Affairs (ZM-PLAN-3559E2186BE22E).
Tenders with no signal (misses): [zppa:ocds-23g63a01-26779544](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26779544) 2026-05-29; [zppa:ocds-23g63a01-26580727](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26580727) 2026-05-22; [zppa:ocds-23g63a01-26604257](https://eprocure.zppa.org.zm/epps/cft/prepareViewCfTWS.do?resourceId=26604257) 2026-05-22.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-01-02 to 2026-05-29; plus lab/corpus_extra/w4ca-zm-zppa-plan-open.jsonl (2830 tenders). Thresholds: lab/bench.py, top of file.
