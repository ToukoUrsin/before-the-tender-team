# PARTIAL: UK: contract termination notice (UK11) that reports an early end: breach, mutual agreement or another reason, not plain completion

**Idea.** Since 2025 every UK buyer must publish a notice when a contract ends. When the end is early (breach, mutual agreement, other reason) the buyer still needs the thing and must buy it again.
**Rule.** If a UK buyer publishes a contract termination notice (UK11) that reports an early end (breach, mutual agreement or another reason, not plain completion), expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Find a Tender (Procurement Act 2023 notices), list from the Find a Tender OCDS data; reason, dates and CPV from the OCDS bulk files of the Open Contracting Data Registry (Open Government Licence v3.0)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 5.0% to 28% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 4.58 (95% interval 0.55 to 38.42) over a baseline of 1.5%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.55 to 45.63) over a baseline of 1.2%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 74 in the file, 32 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 4 of 32 (95% interval 5.0% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.5% (organisation level; after the signal: 12%; n=32) |
| Baseline 2: matched organisations without the signal | 1.2% (196 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 4.58 (95% interval 0.55 to 38.42) |
| Lift over matched organisations | 5.00 (95% interval 0.55 to 45.63) |
| Lead time (signal to tender) | median 86.0 days; middle half 67.0 to 110.2; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 1317; caught 6 (0.5%); missed 1311 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 48 | 4.2% (2) | 0.3% (4 of 1317) | 2.19 |
| balanced | 180 | 32 | 12% (4) | 0.5% (6 of 1317) | 4.58 |
| wide | 365 | 5 | 20% (1) | 0.5% (6 of 1317) | 1.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 32 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 5.0% to 28% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 4.58 (95% interval 0.55 to 38.42) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.55 to 45.63) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 86.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-13: before 11% (2 of 18), after 14% (2 of 14)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 74.

## Out of time
- cut 2026-04-13: before 11% (2 of 18), after 14% (2 of 14). Holds.

## Organisations
- 50 organisations in the signals, 50 found as buyers in the corpus (50 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-08-14: The Police & Crime Commissioner for Sussex, UK11 other, early, no reason given: On-site catering (048608-2025). [source](https://www.find-tender.service.gov.uk/Notice/048608-2025)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) that reports an early end (breach, mutual agreement or another reason, not plain completion), expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-02-10.  
  **Happened** 2025-09-29, 46 days later: The Police & Crime Commissioner for Sussex, Off Site Catering. [fts:060555-2025](https://www.find-tender.service.gov.uk/Notice/060555-2025)
- **Saw** 2026-02-05: Leicester City Council, UK11 other reason, early: Fuel Management System (010551-2026). [source](https://www.find-tender.service.gov.uk/Notice/010551-2026)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) that reports an early end (breach, mutual agreement or another reason, not plain completion), expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-08-04.  
  **Happened** 2026-04-20, 74 days later: Leicester City Council, Fuel Management Tender. [fts:035700-2026](https://www.find-tender.service.gov.uk/Notice/035700-2026)
- **Saw** 2026-05-18: Derbyshire County Council, UK11 other reason, early: Supply and Lay of Bond Coat (045196-2026). [source](https://www.find-tender.service.gov.uk/Notice/045196-2026)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) that reports an early end (breach, mutual agreement or another reason, not plain completion), expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-11-14.  
  **Happened** 2026-10-12, 147 days later: Derbyshire County Council, Supply and Lay of Bond Coat. [fts:096264-2026](https://www.find-tender.service.gov.uk/Notice/096264-2026)
- **Saw** 2026-06-01: Staffordshire County Council, UK11 other reason, early: Framework Agreement for the Provision of Emergency Lighting Inspection, Testing and Maintenance (051152-2026). [source](https://www.find-tender.service.gov.uk/Notice/051152-2026)  
  **Predicted** If a UK buyer publishes a contract termination notice (UK11) that reports an early end (breach, mutual agreement or another reason, not plain completion), expect a Find a Tender tender notice from the same buyer naming the same object, under a different procurement identifier, within 180 days. Window closes 2026-11-28.  
  **Happened** 2026-09-07, 98 days later: Staffordshire County Council, Emergency Lighting Inspection, Testing and Maintenance Services. [fts:084613-2026](https://www.find-tender.service.gov.uk/Notice/084613-2026)

Signals with no tender (false alarms): 2025-09-05 Sunderland City Council (054437-2025); 2026-02-24 UKSA (016689-2026); 2026-04-20 Belfast Health & Social Care Trust (035635-2026).
Tenders with no signal (misses): [fts:112731-2026](https://www.find-tender.service.gov.uk/Notice/112731-2026) 2026-11-27; [fts:111908-2026](https://www.find-tender.service.gov.uk/Notice/111908-2026) 2026-11-26; [fts:112041-2026](https://www.find-tender.service.gov.uk/Notice/112041-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/uk-fts-full.jsonl (346545 tenders). Thresholds: lab/bench.py, top of file.
