# DEAD: UK: council capital programmes that name the item (open tender notice)

**Idea.** A council's capital programme, published with the budget papers, names an item (vehicles, an IT system, equipment, a building scheme) for the coming year; the council then publishes a notice for that item.
**Rule.** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Council capital programme appendices in the budget papers for 2025/26 (cabinet and council meetings January to February 2025) of 11 English councils on ModernGov sites

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.69, interval 0.38 to 1.25, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 198 in the file, 198 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 34 of 198 (95% interval 13% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 13%; n=114) |
| Baseline 2: matched organisations without the signal | 3.4% (17 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 0.69 (95% interval 0.38 to 1.25) |
| Lift over matched organisations | 4.73 (95% interval 2.18 to 10.25) |
| Lead time (signal to tender) | median 129.0 days; middle half 69.0 to 462.2; 88% at least 30 days ahead (n=34) |
| Real tenders in scope | 407; caught 64 (16%); missed 343 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long after the end of the budget year we still wait (0 = 31 March of year Y, 183 = six months more, 240 = to today)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 198 | 13% (25) | 11% (46 of 407) | 0.85 |
| balanced | 183 | 198 | 17% (34) | 16% (64 of 407) | 0.69 |
| wide | 240 | 198 | 19% (37) | 19% (76 of 407) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 198 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 13% to 23% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.69 (95% interval 0.38 to 1.25) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.73 (95% interval 2.18 to 10.25) over a baseline of 3.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 129.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-02-13: before 18% (31 of 175), after 13% (3 of 23)

## Leakage
- Signals with any linked tender: 41. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-13: before 18% (31 of 175), after 13% (3 of 23). Does not hold.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-21: City of York Council, Replacement of Unsound Lighting Columns (UKCNL0083). [source](https://democracy.york.gov.uk/documents/s181084/Annex%201%20-%20Abbreviated%20Capital%20Programme.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-03-12, 415 days later: City of York Council, Structural and visual assessments of City of York Councils Street Lighting Assets in accordance with GN22. [fts:022480-2026](https://www.find-tender.service.gov.uk/Notice/022480-2026)
- **Saw** 2025-01-21: City of York Council, Replacement Vehicles & Plant (UKCNL0066). [source](https://democracy.york.gov.uk/documents/s181084/Annex%201%20-%20Abbreviated%20Capital%20Programme.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-02-13, 23 days later: City of York Council, Elvington Primary School Kitchen Extension & Refurbishment. [cf:bfcc2af4-4dfa-4e2d-be13-5ec3f197fdf6](https://www.contractsfinder.service.gov.uk/Notice/bfcc2af4-4dfa-4e2d-be13-5ec3f197fdf6)
- **Saw** 2025-01-23: Herefordshire Council, Shirehall Refurbishment Phase 2 (UKCNL0090). [source](https://councillors.herefordshire.gov.uk/documents/s50124043/Appendix%20A%20-%20Proposed%20Capital%20Investment%20Additions%20from%20202526.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-05-13, 110 days later: Herefordshire Council, Additional Shirehall Surveys to aid in the mitigation of Planning Conditions. [fts:020821-2025](https://www.find-tender.service.gov.uk/Notice/020821-2025)
- **Saw** 2025-02-04: Wiltshire Council, Frogwell Primary School: internal refurbishment and demolition of old mobile classrooms (UKCNL0197). [source](https://cms.wiltshire.gov.uk/documents/s234970/Appendix%203%20-%20Schools%20Capital%20Programme%202025-26%20to%202030-31.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-04-14, 69 days later: Wiltshire Council, WO2151 Replacement of Temporary Classrooms at Frogwell, Hullavington and Minety Primary Schools. [fts:014926-2025](https://www.find-tender.service.gov.uk/Notice/014926-2025)
- **Saw** 2025-02-13: Gedling Borough Council, Gym Equipment Replacement (UKCNL0099). [source](https://democracy.gedling.gov.uk/documents/s41248/Enc.%202%20for%20Capital%20Programme%20and%20Capital%20Investment%20Strategy%20202526%20to%20202930.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-08-18, 551 days later: Gedling Borough Council, GBC RFQ Parks Development works at Onchan Carlton Nottingham. [fts:078479-2026](https://www.find-tender.service.gov.uk/Notice/078479-2026)

Signals with no tender (false alarms): 2025-02-10 Rotherham Metropolitan Borough Council (UKCNL0001); 2025-02-13 London Borough of Redbridge (UKCNL0065); 2025-02-04 Wiltshire Council (UKCNL0132).
Tenders with no signal (misses): [fts:112720-2026](https://www.find-tender.service.gov.uk/Notice/112720-2026) 2026-11-27; [fts:112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26; [fts:111227-2026](https://www.find-tender.service.gov.uk/Notice/111227-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-04-03 to 2026-11-27; plus lab/corpus_extra/w4-budget-lines-uk-tenders.jsonl (11682 tenders). Thresholds: lab/bench.py, top of file.
