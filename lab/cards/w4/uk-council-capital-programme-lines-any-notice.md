# PARTIAL: UK: council capital programmes that name the item (any procurement notice: tender, planning, direct award, award)

**Idea.** A council's capital programme, published with the budget papers, names an item (vehicles, an IT system, equipment, a building scheme) for the coming year; the council then publishes a notice for that item.
**Rule.** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Council capital programme appendices in the budget papers for 2025/26 (cabinet and council meetings January to February 2025) of 11 English councils on ModernGov sites

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.35 (95% interval 1.00 to 1.84) over a baseline of 35%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 198 in the file, 198 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 98 of 198 (95% interval 43% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 48%; n=120) |
| Baseline 2: matched organisations without the signal | 5.9% (25 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.35 (95% interval 1.00 to 1.84) |
| Lift over matched organisations | 8.14 (95% interval 4.63 to 14.31) |
| Lead time (signal to tender) | median 226.0 days; middle half 93.5 to 388.0; 93% at least 30 days ahead (n=98) |
| Real tenders in scope | 2079; caught 298 (14%); missed 1781 |
| Of those in Viran's dataset | 11 in scope, 4 caught |

## What to tune: how long after the end of the budget year we still wait (0 = 31 March of year Y, 183 = six months more, 240 = to today)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0 | 198 | 39% (77) | 9.0% (187 of 2079) | 1.41 |
| balanced | 183 | 198 | 49% (98) | 14% (298 of 2079) | 1.35 |
| wide | 240 | 198 | 52% (103) | 16% (327 of 2079) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 198 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 43% to 56% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 1.00 to 1.84) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.14 (95% interval 4.63 to 14.31) over a baseline of 5.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 226.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-13: before 50% (88 of 175), after 43% (10 of 23)

## Leakage
- Signals with any linked tender: 105. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-02-13: before 50% (88 of 175), after 43% (10 of 23). Holds.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-04: Wiltshire Council, Frogwell Primary school: emergency lighting, rainwater goods (UKCNL0137). [source](https://cms.wiltshire.gov.uk/documents/s234970/Appendix%203%20-%20Schools%20Capital%20Programme%202025-26%20to%202030-31.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-03-26, 50 days later: Wiltshire Council, WO2151 Replacement of Temporary Classrooms at Frogwell, Hullavington and Minety Primary Schools. [fts:011315-2025](https://www.find-tender.service.gov.uk/Notice/011315-2025)
- **Saw** 2025-02-10: Rotherham Metropolitan Borough Council, Replacement of Refuse Collection Vehicles (UKCNL0006). [source](https://moderngov.rotherham.gov.uk/documents/s150496/Appendix%203A%20-%20Proposed%20Capital%20Investments%20Summary.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-07-13, 518 days later: Rotherham Metropolitan Borough Council, 24-047 Purchase of Refuse Collection Vehicles. [cf:9a87c87c-7daa-4121-8226-bf1fd51e2de7](https://www.contractsfinder.service.gov.uk/Notice/9a87c87c-7daa-4121-8226-bf1fd51e2de7)
- **Saw** 2025-02-12: Stevenage Borough Council, Fire door survey and remedial works across corporate estate (UKCNL0012). [source](https://democracy.stevenage.gov.uk/documents/s38460/6%20Appendix%20A%20General%20Fund%20Capital%20Growth%20Bids.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-09-26, 226 days later: Stevenage Borough Council, Refurbish 36 fire doors to the BTC. [fts:059961-2025](https://www.find-tender.service.gov.uk/Notice/059961-2025)
- **Saw** 2025-02-13: Brighton & Hove City Council, Carbon Reduction Measures to Operational Buildings (UKCNL0188). [source](https://democracy.brighton-hove.gov.uk/documents/s205602/Appendix%205%20-%20Capital%20Strategy%20including%20the%20Capital%20Investment%20Programme%20202526.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2026-02-06, 358 days later: Brighton and Hove City Council, BHCC JB Strategic Energy Partnership. [fts:011186-2026](https://www.find-tender.service.gov.uk/Notice/011186-2026)
- **Saw** 2025-02-18: London Borough of Newham, Technology Enabled Care (Devices) (UKCNL0035). [source](https://mgov.newham.gov.uk/documents/s178461/Appendix%20C1%20-%20Annex%201%20Capital%20Programme.pdf)  
  **Predicted** If a council's published capital programme names an item for year Y, expect a notice from that council naming the same item between the meeting day and the end of year Y (31 March); wider settings add six months or run to today. Window closes 2026-09-30.  
  **Happened** 2025-05-22, 93 days later: Newham Council, Technology Enabled Care. [fts:024511-2025](https://www.find-tender.service.gov.uk/Notice/024511-2025)

Signals with no tender (false alarms): 2025-02-12 Stevenage Borough Council (UKCNL0011); 2025-01-21 City of York Council (UKCNL0079); 2025-02-04 Wiltshire Council (UKCNL0143).
Tenders with no signal (misses): [fts:112517-2026](https://www.find-tender.service.gov.uk/Notice/112517-2026) 2026-11-27; [fts:112674-2026](https://www.find-tender.service.gov.uk/Notice/112674-2026) 2026-11-27; [fts:112720-2026](https://www.find-tender.service.gov.uk/Notice/112720-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-04-03 to 2026-11-27; plus lab/corpus_extra/w4-budget-lines-uk-tenders.jsonl (11682 tenders). Thresholds: lab/bench.py, top of file.
