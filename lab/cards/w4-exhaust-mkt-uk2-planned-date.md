# PROVEN: UK: the tender-notice date stated in a preliminary market engagement notice (UK2), kept or not

**Idea.** The notice states the estimated date of the tender notice; a supplier wants to know whether the tender really appears around that date.
**Rule.** If a UK buyer states an estimated tender-notice date in a preliminary market engagement notice (UK2), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender OCDS bulk files (Open Contracting Data Registry, publication 41), field tender.communication.futureNoticeDate

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5678 in the file, 4600 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 1155 of 4600 (95% interval 24% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 75% (organisation level; after the signal: 85%; n=4593) |
| Baseline 2: matched organisations without the signal | 63% (256 control organisations) |
| Same organisations, same length of time just before the signal | 77% |
| Lift over random days | 1.13 (95% interval 1.10 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.34 (95% interval 1.31 to 1.37) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 782 of 2602 codes ever seen in a notice |
| Lead time (signal to tender) | median 40.0 days; middle half 21.0 to 66.0; 63% at least 30 days ahead (n=1155) |
| Real tenders in scope | 18452; caught 1214 (6.6%); missed 17238 |
| Of those in Viran's dataset | 143 in scope, 1 caught |

## What to tune: how many days after the stated date we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 14 | 4800 | 19% (908) | 5.0% (927 of 18452) | 1.15 |
| balanced | 30 | 4600 | 25% (1155) | 6.6% (1214 of 18452) | 1.13 |
| wide | 90 | 3955 | 36% (1421) | 9.1% (1681 of 18452) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4600 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 24% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 46 of 2109 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.13 (95% interval 1.10 to 1.15) over a baseline of 75%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 40.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-18: before 24% (785 of 3223), after 27% (370 of 1377)

## Leakage
- Signals with any linked tender: 2109. Tender on or before the signal (and none after): 46. Same procedure as the signal: 0. Share not ahead: 2.2%.
- Hits inside 7 days: 102 (8.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2602; already in a notice on or before the signal date: 782; only ever in awards, direct awards or prior notices (no call): 493.

## Out of time
- cut 2026-03-18: before 24% (785 of 3223), after 27% (370 of 1377). Holds.

## Organisations
- 1159 organisations in the signals, 1158 found as buyers in the corpus (1158 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-20: UK Atomic Energy Authority, SGT Blast Air Coolers | CPV 42500000 45310000 45350000 (OCDS-H6VHTK-051955). [source](https://www.find-tender.service.gov.uk/Notice/023430-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a preliminary market engagement notice (UK2), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2025-06-22.  
  **Happened** 2025-05-28, 8 days later: UK Atomic Energy Authority, SGT Blast Air Coolers. [FTS-028254-2025](https://www.find-tender.service.gov.uk/Notice/028254-2025)
- **Saw** 2025-06-19: NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust), North Wales Fleet Maintenance & Service Arrangements | CPV 50111000 (OCDS-H6VHTK-054F8E). [source](https://www.find-tender.service.gov.uk/Notice/033541-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a preliminary market engagement notice (UK2), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2025-08-01.  
  **Happened** 2025-07-10, 21 days later: NHS Wales Shared Services Partnership-Procurement Services (hosted by Velindre University NHS Trust), North Wales Fleet Maintenance & Service Arrangements. [FTS-038825-2025](https://www.find-tender.service.gov.uk/Notice/038825-2025)
- **Saw** 2025-07-15: Leicestershire County Council, trading as ESPO, 150_25 Pest Control Products and Services | CPV 24000000 33691000 77231200 90922000 (OCDS-H6VHTK-051AA4). [source](https://www.find-tender.service.gov.uk/Notice/040056-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a preliminary market engagement notice (UK2), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2025-09-21.  
  **Happened** 2025-09-19, 66 days later: Leicestershire County Council, trading as ESPO, 150_25 Pest Control Products and Services. [FTS-058110-2025](https://www.find-tender.service.gov.uk/Notice/058110-2025)
- **Saw** 2025-11-06: UK Research & Innovation (UKRI), UKRI-5679 Pilz Safety Equipment | CPV 35113000 (OCDS-H6VHTK-05DBF3). [source](https://www.find-tender.service.gov.uk/Notice/071684-2025)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a preliminary market engagement notice (UK2), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2026-01-01.  
  **Happened** 2025-12-16, 40 days later: UK Research & Innovation (UKRI), UKRI-5679 Pilz Safety Equipment. [FTS-083265-2025](https://www.find-tender.service.gov.uk/Notice/083265-2025)
- **Saw** 2026-05-28: Leicestershire County Council, trading as ESPO, 161_27 Artist Grounds’, Brushes, Art Pads and Painting Tools | CPV 37800000 39224210 30197600 39162000 (OCDS-H6VHTK-069373). [source](https://www.find-tender.service.gov.uk/Notice/050151-2026)  
  **Predicted** If a UK buyer states an estimated tender-notice date in a preliminary market engagement notice (UK2), expect the tender notice (UK4) with the same procurement identifier within 30 days before or after that date. Window closes 2026-10-04.  
  **Happened** 2026-09-03, 98 days later: Leicestershire County Council, trading as ESPO, 161_27 Artist Grounds’, Brushes, Art Pads and Painting Tools. [FTS-083497-2026](https://www.find-tender.service.gov.uk/Notice/083497-2026)

Signals with no tender (false alarms): 2025-02-25 Foreign, Commonwealth and Development Office (OCDS-H6VHTK-04E7B2); 2025-09-03 Merthyr Tydfil Housing Association (OCDS-H6VHTK-0592E2); 2026-02-24 The Borough Council of Calderdale (OCDS-H6VHTK-065AE5).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-111927-2026](https://www.find-tender.service.gov.uk/Notice/111927-2026) 2026-11-26; [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.
