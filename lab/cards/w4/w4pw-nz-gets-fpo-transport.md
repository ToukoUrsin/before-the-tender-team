# PARTIAL: New Zealand: future procurement opportunities on GETS, transport

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (6 scoreable signals (need 30)); fails: lead time (median 24.0 days (need 30)); fails: holds after the cut date (cut 2025-01-13: before 25% (1 of 4), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 6 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 3 of 6 (95% interval 19% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 5 codes ever seen in a notice |
| Lead time (signal to tender) | median 24.0 days; middle half 24.0 to 39.5; 33% at least 30 days ahead (n=3) |
| Real tenders in scope | 32; caught 5 (16%); missed 27 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 8 | 50% (4) | 16% (5 of 32) | n/a |
| balanced | 365 | 6 | 50% (3) | 16% (5 of 32) | n/a |
| wide | 730 | 3 | 0% (0) | 16% (5 of 32) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 6 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 19% to 81% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 5 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 6 of 9 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 24.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-13: before 25% (1 of 4), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 9. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-13: before 25% (1 of 4), after 100% (2 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 7 organisations in the signals, 6 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-13: Health New Zealand (Te Whatu Ora), Advance Notice: Registrations of Interest (ROI) - Emergency Air Ambulance Helicopter Service (EAAHS) | 25130000 - Aircraft 78110000 - Passenger transport 85000000 - Healthcare Service | open Q4 2024 | indicative release Q1 2025 | value - | Awaiting approval (30840913). [source](https://web.archive.org/web/20250113173035/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-01-13.  
  **Happened** 2025-02-06, 24 days later: Health New Zealand (Te Whatu Ora), Emergency Air Ambulance Helicopter Services. [gets-nz:31018032](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=31018032)
- **Saw** 2025-06-21: Health New Zealand (Te Whatu Ora), Domestic Courier Services | 78000000 - Transportation and Storage and Mail Services 85000000 - Healthcare Se | open Q2 2025 | indicative release Q3 2025 | value $500K - $1M | Awaiting approval (31902731). [source](https://web.archive.org/web/20250621191639/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-06-21.  
  **Happened** 2025-07-15, 24 days later: Health New Zealand (Te Whatu Ora), Domestic Courier Services. [gets-nz:32076983](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=32076983)
- **Saw** 2025-11-18: Hawke's Bay Regional Council, Hawke's Bay Urban Bus Services (Napier and Hastings) | 78110000 - Passenger transport | open Q4 2025 | indicative release Q1 2026 | value - | Awaiting approval (32990715). [source](https://web.archive.org/web/20251118163805/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-11-18.  
  **Happened** 2026-01-12, 55 days later: Hawke's Bay Regional Council, Hawke's Bay Regional Council Public Transport Contract: Napier-Hastings Unit. [gets-nz:33280663](https://www.gets.govt.nz/HBRC/ExternalTenderDetails.htm?id=33280663)

Signals with no tender (false alarms): 2021-07-17 Ministry of Defence (24539782); 2021-09-05 Pharmaceutical Management Agency (24762095); 2023-05-27 Waipa District Council (27420647).
Tenders with no signal (misses): [gets-nz:35423316](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=35423316) 2026-11-04; [gets-nz:35143307](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=35143307) 2026-10-08; [gets-nz:34652993](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=34652993) 2026-08-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
