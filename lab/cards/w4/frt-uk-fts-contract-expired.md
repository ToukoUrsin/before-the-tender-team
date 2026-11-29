# DEAD: UK control: contract termination notice (UK11) for a contract that simply ran to its end

**Idea.** Control for frt-uk-fts-contract-terminated-early: the same notice type, but the contract was completed or expired on time.
**Rule.** If a UK buyer publishes a contract termination notice (UK11) for a contract that was completed or expired on time, expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Find a Tender (Procurement Act 2023 notices), list from the Find a Tender OCDS data; reason, dates and CPV from the OCDS bulk files of the Open Contracting Data Registry (Open Government Licence v3.0)

**Verdict: DEAD.** almost never followed by a tender: 1.4% of 221, interval tops out at 3.9%

| | |
|---|---|
| Signals | 502 in the file, 221 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.4%: 3 of 221 (95% interval 0.5% to 3.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.4% (organisation level; after the signal: 1.4%; n=221) |
| Baseline 2: matched organisations without the signal | 0.3% (356 control organisations) |
| Same organisations, same length of time just before the signal | 5.4% |
| Lift over random days | 0.99 (95% interval 0.23 to 4.29) |
| Lift over matched organisations | 3.18 (95% interval 0.38 to 26.89) |
| Lead time (signal to tender) | median 103.0 days; middle half 67.0 to 113.0; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 3878; caught 8 (0.2%); missed 3870 |
| Of those in Viran's dataset | 17 in scope, 0 caught |

## What to tune: how long we wait for the new tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 376 | 0.5% (2) | 0.1% (5 of 3878) | 0.76 |
| balanced | 180 | 221 | 1.4% (3) | 0.2% (8 of 3878) | 0.99 |
| wide | 365 | 47 | 4.3% (2) | 0.2% (8 of 3878) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 221 scoreable signals (need 30)
- FAIL **hit rate**: 1.4%, 95% interval 0.5% to 3.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.23 to 4.29) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.18 (95% interval 0.38 to 26.89) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 103.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-04-08: before 1.3% (2 of 156), after 1.5% (1 of 65)

## Leakage
- Signals with any linked tender: 7. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 502.

## Out of time
- cut 2026-04-08: before 1.3% (2 of 156), after 1.5% (1 of 65). Does not hold.

## Organisations
- 117 organisations in the signals, 117 found as buyers in the corpus (117 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-23: Tees Valley Combined Authority, UK11 expired: Valuation if Middleton Grange Shopping Centre (058733-2025). [source](https://www.find-tender.service.gov.uk/Notice/058733-2025)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) for a contract that was completed or expired on time, expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-03-22.  
  **Happened** 2025-10-24, 31 days later: Tees Valley Combined Authority, HMDC-PROC-0049 - Middleton Grange Shopping Centre Asset Manager. [fts:068253-2025](https://www.find-tender.service.gov.uk/Notice/068253-2025)
- **Saw** 2025-11-10: Luton Council, UK11 expired: RFE - Supported accommodation agency for child placement (072349-2025). [source](https://www.find-tender.service.gov.uk/Notice/072349-2025)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) for a contract that was completed or expired on time, expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-05-09.  
  **Happened** 2026-03-13, 123 days later: Luton Council, AT1487 Independent Foster Agencies Provision. [fts:022666-2026](https://www.find-tender.service.gov.uk/Notice/022666-2026)
- **Saw** 2026-04-29: Natural History Museum, UK11 expired: NHM150 Western Galleries Feasibility - Lead Designer (039248-2026). [source](https://www.find-tender.service.gov.uk/Notice/039248-2026)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) for a contract that was completed or expired on time, expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-10-26.  
  **Happened** 2026-08-10, 103 days later: Natural History Museum, NHM150 Western Galleries – Visitor Flow and Circulation Consultant. [fts:075902-2026](https://www.find-tender.service.gov.uk/Notice/075902-2026)

Signals with no tender (false alarms): 2025-05-01 UK Research & Innovation (018433-2025); 2026-02-11 ORDNANCE SURVEY LIMITED (012320-2026); 2026-04-08 Tees Valley Combined Authority (031695-2026).
Tenders with no signal (misses): [fts:112403-2026](https://www.find-tender.service.gov.uk/Notice/112403-2026) 2026-11-27; [fts:112426-2026](https://www.find-tender.service.gov.uk/Notice/112426-2026) 2026-11-27; [fts:112516-2026](https://www.find-tender.service.gov.uk/Notice/112516-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/uk-fts-full.jsonl (346545 tenders). Thresholds: lab/bench.py, top of file.
