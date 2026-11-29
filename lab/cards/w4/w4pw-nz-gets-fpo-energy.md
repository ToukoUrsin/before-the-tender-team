# PARTIAL: New Zealand: future procurement opportunities on GETS, energy

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (4 scoreable signals (need 30)); fails: hit rate (25%, 95% interval 4.6% to 70% (lower end must reach 10%)); fails: holds after the cut date (cut 2025-04-24: before 33% (1 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 8 in the file, 4 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 1 of 4 (95% interval 4.6% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 2 codes ever seen in a notice |
| Lead time (signal to tender) | median 47.0 days; middle half 47.0 to 47.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 5; caught 2 (40%); missed 3 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6 | 33% (2) | 40% (2 of 5) | n/a |
| balanced | 365 | 4 | 25% (1) | 40% (2 of 5) | n/a |
| wide | 730 | 2 | 50% (1) | 40% (2 of 5) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 4 scoreable signals (need 30)
- FAIL **hit rate**: 25%, 95% interval 4.6% to 70% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 2 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 5 of 8 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-04-24: before 33% (1 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 8. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-04-24: before 33% (1 of 3), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 6 organisations in the signals, 5 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-27: Waimate District Council, Contract 21-21 Queen Street Wastewater & Stormwater Improvements | 83101500 - Water and sewer utilities 83101800 - Electric utilities | open Q1 2021 | indicative release Q1 2021 | value $250K - $500K | Confirmed (23889352). [source](https://www.gets.govt.nz/WAIMDC/ExternalTenderDetails.htm?id=23889352)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-01-27.  
  **Happened** 2021-03-15, 47 days later: Waimate District Council, Contract 21-21 RFT Queen Street Wastewater & Stormwater Improvements. [gets-nz:24027786](https://www.gets.govt.nz/WAIMDC/ExternalTenderDetails.htm?id=24027786)

Signals with no tender (false alarms): 2021-06-19 KiwiRail Group (24416083); 2025-04-24 Wellington Water Limited (31509278); 2025-05-24 New Zealand Defence Force (31704205).
Tenders with no signal (misses): [gets-nz:32019214](https://www.gets.govt.nz/NZDF/ExternalTenderDetails.htm?id=32019214) 2025-07-09; [gets-nz:31381852](https://www.gets.govt.nz/KRG/ExternalTenderDetails.htm?id=31381852) 2025-04-10; [gets-nz:25408633](https://www.gets.govt.nz/WWL/ExternalTenderDetails.htm?id=25408633) 2022-02-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
