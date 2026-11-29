# PROVEN: UK: pipeline notices, anchored on the planned tender date stated in the FIRST notice

**Idea.** A UK pipeline notice states the date the buyer plans to publish the tender; the tender comes close to that date, a little late.
**Rule.** If a pipeline notice states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender pipeline notices (UK1), from the OCDS bulk files of the Open Contracting Data Registry (publication 41)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1150 in the file, 921 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 153 of 921 (95% interval 14% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 94%; n=619) |
| Baseline 2: matched organisations without the signal | 82% (310 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.00 (95% interval 0.97 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.10 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 77 of 339 codes ever seen in a notice |
| Lead time (signal to tender) | median 121.0 days; middle half 49.0 to 190.0; 87% at least 30 days ahead (n=153) |
| Real tenders in scope | 10448; caught 171 (1.6%); missed 10277 |
| Of those in Viran's dataset | 51 in scope, 0 caught |

## What to tune: how long after the planned date we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1014 | 13% (132) | 1.3% (138 of 10448) | 1.01 |
| balanced | 180 | 921 | 17% (153) | 1.6% (171 of 10448) | 1.00 |
| wide | 365 | 624 | 19% (120) | 1.9% (201 of 10448) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 921 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 14% to 19% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 215 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.97 to 1.03) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 121.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-23: before 14% (93 of 651), after 22% (60 of 270)

## Leakage
- Signals with any linked tender: 215. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.9%.
- Hits inside 7 days: 5 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 339; already in a notice on or before the signal date: 77; only ever in awards, direct awards or prior notices (no call): 124.

## Out of time
- cut 2025-05-23: before 14% (93 of 651), after 22% (60 of 270). Holds.

## Organisations
- 373 organisations in the signals, 371 found as buyers in the corpus (365 exact name, 5 by name inside name, 1 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-30: Coventry City Council, Adults Long Term Home Support | CPV 85300000 (OCDS-H6VHTK-050A75). [source](https://www.find-tender.service.gov.uk/Notice/018093-2025)  
  **Predicted** If a pipeline notice states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2025-11-28.  
  **Happened** 2025-05-23, 23 days later: Coventry City Council, Adults Long Term Home Support. [FTS-026667-2025](https://www.find-tender.service.gov.uk/Notice/026667-2025)
- **Saw** 2025-05-30: Sunderland City Council, Minor Works Framework | CPV 45000000 (OCDS-H6VHTK-052998). [source](https://www.find-tender.service.gov.uk/Notice/028746-2025)  
  **Predicted** If a pipeline notice states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-07-03.  
  **Happened** 2026-03-25, 299 days later: Sunderland City Council, Minor Works Framework. [FTS-027321-2026](https://www.find-tender.service.gov.uk/Notice/027321-2026)
- **Saw** 2025-09-02: MHRA, CPRD Safe Programme | CPV 72000000 (OCDS-H6VHTK-059217). [source](https://www.find-tender.service.gov.uk/Notice/053130-2025)  
  **Predicted** If a pipeline notice states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-03-28.  
  **Happened** 2025-10-21, 49 days later: MHRA, CPRD Safe Programme. [FTS-067031-2025](https://www.find-tender.service.gov.uk/Notice/067031-2025)
- **Saw** 2025-10-02: SUPPLY CHAIN COORDINATION LIMITED, Fresh Food & Food to Go | CPV 03142500 03221000 15000000 15110000 15111100 15112000 151121 (OCDS-H6VHTK-05A666). [source](https://www.find-tender.service.gov.uk/Notice/061570-2025)  
  **Predicted** If a pipeline notice states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-10-06.  
  **Happened** 2026-04-10, 190 days later: SUPPLY CHAIN COORDINATION LIMITED, Fresh Food & Food to Go. [FTS-032653-2026](https://www.find-tender.service.gov.uk/Notice/032653-2026)
- **Saw** 2025-10-21: THE GUINNESS PARTNERSHIP LIMITED, Mechanical, Electrical, and Plumbing Servicing and Capital Works | CPV 42122000 42511110 45331000 45350000 51543400 71314100 (OCDS-H6VHTK-05D0C5). [source](https://www.find-tender.service.gov.uk/Notice/067126-2025)  
  **Predicted** If a pipeline notice states a planned tender date, expect the Find a Tender tender notice (UK4) with the same procurement identifier between 60 days before and 180 days after that date. Window closes 2026-05-30.  
  **Happened** 2026-02-19, 121 days later: THE GUINNESS PARTNERSHIP LIMITED, Mechanical, Electrical, and Plumbing Servicing and Capital Works. [FTS-015037-2026](https://www.find-tender.service.gov.uk/Notice/015037-2026)

Signals with no tender (false alarms): 2025-02-26 North Kesteven District Council (OCDS-H6VHTK-04E81A); 2025-05-21 Transport for London (OCDS-H6VHTK-051C2D); 2025-05-23 University Hospitals Sussex NHS Foundation Trust (OCDS-H6VHTK-05247E).
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-112171-2026](https://www.find-tender.service.gov.uk/Notice/112171-2026) 2026-11-26; [FTS-112126-2026](https://www.find-tender.service.gov.uk/Notice/112126-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/uk-fts-notices.jsonl (66788 tenders). Thresholds: lab/bench.py, top of file.
