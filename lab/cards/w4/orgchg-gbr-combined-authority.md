# PARTIAL: England: an Order founds a new combined authority -> its first own call

**Idea.** A new combined authority gets devolved budgets (adult skills, employment support, transport) and has to buy delivery in its own name; the founding instrument is public long before the first call.
**Rule.** If an Order or Regulations found a new combined authority or combined county authority, expect its first call for competition in its own name within 24 months of the day the instrument was made, most likely adult training or employment support.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** legislation.gov.uk: statutory instruments founding combined authorities and combined county authorities (title search feed)

**Verdict: PARTIAL.** fails: enough signals (3 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 5.00 (95% interval 0.58 to 43.35) over a baseline of 6.7%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.06 (95% interval 0.62 to 6.83) over a baseline of 40%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-02-27: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 11 in the file, 3 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 3 of 3 (95% interval 44% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.7% (organisation level; after the signal: 100%; n=3) |
| Baseline 2: matched organisations without the signal | 40% (25 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 5.00 (95% interval 0.58 to 43.35) |
| Lift over matched organisations | 2.06 (95% interval 0.62 to 6.83) |
| Lead time (signal to tender) | median 478.0 days; middle half 421.5 to 501.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 73; caught 43 (59%); missed 30 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the instrument was made we wait for the first own call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 5 | 40% (2) | 2.7% (2 of 73) | 3.08 |
| balanced | 730 | 3 | 100% (3) | 59% (43 of 73) | 5.00 |
| wide | 1095 | 0 | n/a (0) | 100% (73 of 73) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 44% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.00 (95% interval 0.58 to 43.35) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.06 (95% interval 0.62 to 6.83) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 478.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-27: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-27: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 11 organisations in the signals, 5 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-19: York and North Yorkshire Combined Authority, New authority founded by The York and North Yorkshire Combined Authority Order 2023, made 2023-12-19. [source](https://www.legislation.gov.uk/uksi/2023/1432/made)  
  **Predicted** If an Order or Regulations found a new combined authority or combined county authority, expect its first call for competition in its own name within 24 months of the day the instrument was made, most likely adult training or employment support. Window closes 2025-12-18.  
  **Happened** 2025-04-10, 478 days later: York and North Yorkshire Combined Authority, Cultural Awareness Training Programme. [FTS-014393-2025](https://www.find-tender.service.gov.uk/Notice/014393-2025)
- **Saw** 2024-02-27: East Midlands Combined County Authority, New authority founded by The East Midlands Combined County Authority Regulations 2024, made 2024-02-27. [source](https://www.legislation.gov.uk/uksi/2024/232/made)  
  **Predicted** If an Order or Regulations found a new combined authority or combined county authority, expect its first call for competition in its own name within 24 months of the day the instrument was made, most likely adult training or employment support. Window closes 2026-02-26.  
  **Happened** 2025-08-05, 525 days later: East Midlands Combined County Authority, Learning Partners-Youth Trailblazer-EMCCA. [FTS-046080-2025](https://www.find-tender.service.gov.uk/Notice/046080-2025)
- **Saw** 2024-03-20: North East Mayoral Combined Authority, New authority founded by The North East Mayoral Combined Authority (Establishment and Functions) Order 2024, made 2024-03-20. [source](https://www.legislation.gov.uk/uksi/2024/402/made)  
  **Predicted** If an Order or Regulations found a new combined authority or combined county authority, expect its first call for competition in its own name within 24 months of the day the instrument was made, most likely adult training or employment support. Window closes 2026-03-20.  
  **Happened** 2025-03-20, 365 days later: North East Combined Authority, Connect to Work. [FTS-010444-2025](https://www.find-tender.service.gov.uk/Notice/010444-2025)
Tenders with no signal (misses): [FTS-112005-2026](https://www.find-tender.service.gov.uk/Notice/112005-2026) 2026-11-26; [FTS-098708-2026](https://www.find-tender.service.gov.uk/Notice/098708-2026) 2026-10-19; [FTS-096714-2026](https://www.find-tender.service.gov.uk/Notice/096714-2026) 2026-10-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls.jsonl (222664 tenders). Thresholds: lab/bench.py, top of file.
